"""Metamorphic as_of temporal leakage tests (OBJ-5, REV-02)."""

from __future__ import annotations

import pandas as pd

from aws_capstone_project.agent.tools import GuardedToolset
from aws_capstone_project.sim.simulator import generate_run
from aws_capstone_project.stream.consumer_join import join_and_aggregate


def test_obj5_metamorphic_as_of_leakage_invariance() -> None:
    run = generate_run("S1", seed=42, n_parts=400, inject_faults=False)
    lake_df, _ = join_and_aggregate(run)

    # Choose as_of strictly inside Batch A (first 200 parts) before Batch B starts
    as_of = float(lake_df.iloc[150]["ts_exit"])
    t_before = GuardedToolset(lake_df, run.maintenance_events, run.state_snapshots)

    batches_before = t_before.dispatch("defect_rate_by_batch_and_window", {"run_id": run.run_id, "as_of": as_of})
    sensors_before = t_before.dispatch("sensor_summaries", {"run_id": run.run_id, "as_of": as_of})
    score_before = t_before.dispatch("hypothesis_scorer", {"run_id": run.run_id, "as_of": as_of})

    # Append post-as_of future part rows, future ingest_ts rows, and future DDB snapshots
    future_row = lake_df.iloc[0].to_dict()
    future_row["part_id"] = f"{run.run_id}_FUTURE_ENTER"
    future_row["ts_enter"] = as_of + 10.0
    future_row["ts_exit"] = as_of + 12.0
    future_row["ingest_ts"] = as_of + 12.1
    future_row["batch_id"] = "Batch_FUTURE"
    future_row["defect"] = 1

    future_ingest = lake_df.iloc[1].to_dict()
    future_ingest["part_id"] = f"{run.run_id}_FUTURE_INGEST"
    future_ingest["ts_enter"] = as_of - 5.0
    future_ingest["ts_exit"] = as_of - 3.0
    future_ingest["ingest_ts"] = as_of + 50.0
    future_ingest["batch_id"] = "Batch_FUTURE"
    future_ingest["defect"] = 1

    augmented_df = pd.concat([lake_df, pd.DataFrame([future_row, future_ingest])], ignore_index=True)
    augmented_snaps = list(run.state_snapshots) + [
        {
            "PK": f"RUN#{run.run_id}#BATCH",
            "SK": f"{as_of + 1.0:.3f}",
            "run_id": run.run_id,
            "effective_ts": as_of + 1.0,
            "batch_id": "Batch_FUTURE",
        }
    ]
    t_after = GuardedToolset(augmented_df, run.maintenance_events, augmented_snaps)

    batches_after = t_after.dispatch("defect_rate_by_batch_and_window", {"run_id": run.run_id, "as_of": as_of})
    sensors_after = t_after.dispatch("sensor_summaries", {"run_id": run.run_id, "as_of": as_of})
    score_after = t_after.dispatch("hypothesis_scorer", {"run_id": run.run_id, "as_of": as_of})

    assert batches_before == batches_after
    assert sensors_before == sensors_after
    assert score_before == score_after
    assert batches_after["active_batch_as_of"] == "Batch_A"
