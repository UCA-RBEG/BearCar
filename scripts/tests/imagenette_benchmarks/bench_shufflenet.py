from benchy import benchmark
import torch.nn as nn
import torchvision.models as models

# model = models.shufflenet_v2_x0_5(weights=None, num_classes=10)
# model = models.shufflenet_v2_x1_0(weights=None, num_classes=10)
model = models.shufflenet_v2_x1_5(weights=None, num_classes=10)


print("Benchmarking ShuffleNet...")
benchmark(model)
