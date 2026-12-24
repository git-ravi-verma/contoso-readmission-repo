"""Illustrative training configuration loader (synthetic course exercise).

No real health records are included or accessed.
"""

from pathlib import Path


def describe_training_inputs() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    print('Environment definition:', repo_root / 'envs' / 'train.yml')
    print('Data snapshot pointer:', repo_root / 'configs' / 'train-config.yml')


if __name__ == '__main__':
    describe_training_inputs()
