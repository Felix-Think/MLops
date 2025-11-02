
import os
from torchvision import datasets, transforms
# load MNIST dataset

train_set = datasets.MNIST(
    root = './data/raw',
    train = True,
    download = True,
    transform = transforms.ToTensor()
)