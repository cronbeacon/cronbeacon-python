__version__ = "0.0.1"


def __getattr__(name: str):
    raise NotImplementedError(
        "The cronbeacon Python SDK is not yet released. "
        "Track progress at https://github.com/cronbeacon/cronbeacon-python"
    )
