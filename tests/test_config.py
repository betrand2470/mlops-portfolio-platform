from mlops_platform.config import load_config


def test_load_config():
    config = load_config("configs/dev.yaml")
    assert config["project"]["name"] == "mlops_portfolio_platform"
    assert config["model"]["type"] == "random_forest"