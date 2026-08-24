import hydra
from omegaconf import DictConfig

from generate_dataset import generate_telco_dataset_with_drift


@hydra.main(version_base=None, config_path="../conf", config_name="config")
def main(cfg: DictConfig) -> None:
    print("Running dataset generation with Hydra")
    print(f"Samples: {cfg.dataset.samples}")
    print(f"Output: {cfg.dataset.output}")

    generate_telco_dataset_with_drift(
        n_samples=cfg.dataset.samples,
        output_file=cfg.dataset.output,
    )


if __name__ == "__main__":
    main()
