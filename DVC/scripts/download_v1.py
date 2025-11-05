
import os
from torchvision import datasets, transforms
# load MNIST dataset

train_set = datasets.MNIST(
    root = './data',
    train = True,
    download = True,
    transform = transforms.ToTensor()
)

test_set = datasets.MNIST(
    root = "./data",
    train = False,
    download = True,
    transform = transforms.ToTensor()
)