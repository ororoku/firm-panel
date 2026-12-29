import logging
import subprocess
from pathlib import Path

import hydra
from hydra.core.hydra_config import HydraConfig
from omegaconf import DictConfig

from firm_panel.panel import (
    build_panel,
    load_deflator,
    load_table,
    summarize_panel,
)
from firm_panel.plot import save_bar_charts
from firm_panel.schemas import FirmYearSchema, PatentSchema

log = logging.getLogger(__name__)


def get_commit() -> str:
    """Return the commit ID, with "-dirty" if tracked files have been changed."""
    command = ["git", "describe", "--always", "--dirty"]
    return subprocess.run(command, capture_output=True, text=True).stdout.strip()


@hydra.main(version_base="1.3", config_path="conf", config_name="config")
def main(cfg: DictConfig) -> None:
    output_dir = Path(HydraConfig.get().runtime.output_dir)
    log.info("commit: %s", get_commit())

    data_dir = Path(cfg.data_dir)
    firms = load_table(data_dir / "firms.csv", FirmYearSchema)
    patents = load_table(data_dir / "patents.csv", PatentSchema)
    deflator = load_deflator(data_dir, cfg.deflator_source)

    panel = build_panel(
        firms, patents, deflator, cfg.period.start_year, cfg.period.end_year
    )
    log.info("firm-years: %d of %d", len(panel), len(firms))
    log.info("deflator_source: %s", cfg.deflator_source)
    panel.to_csv(output_dir / "panel.csv", index=False)

    summary = summarize_panel(panel, cfg.group_by)
    summary.to_csv(output_dir / "summary.csv", index=False)
    save_bar_charts(summary, cfg.group_by, output_dir / "summary.png")
    log.info("summary:\n%s", summary.round(3).to_string(index=False))


if __name__ == "__main__":
    main()
