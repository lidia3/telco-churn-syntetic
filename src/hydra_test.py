import hydra
from omegaconf import DictConfig, OmegaConf


@hydra.main(version_base=None, config_path="../conf", config_name="config")
def main(cfg: DictConfig) -> None:
    print("Hydra configuration:")
    print(OmegaConf.to_yaml(cfg))

    print(f"Samples: {cfg.dataset.samples}")
    print(f"Output: {cfg.dataset.output}")


if __name__ == "__main__":
    main()
