"""Quick check that a freshly built Docker image works."""
import platform

import ale_py
import gymnasium as gym
import sklearn
import torch
import torchaudio
import torchvision
import transformers
import xgboost
from stable_baselines3.common.callbacks import ProgressBarCallback

print("Platform:", platform.machine(), "- Python", platform.python_version())
for lib in (torch, torchvision, torchaudio, sklearn, transformers, xgboost):
    print(lib.__name__, lib.__version__)

ProgressBarCallback()  # requires the rich library
gym.register_envs(ale_py)
for name in ("LunarLander-v3", "BipedalWalker-v3", "ALE/Breakout-v5"):
    env = gym.make(name)
    env.reset(seed=42)
    env.step(env.action_space.sample())
    print(name, "OK")
