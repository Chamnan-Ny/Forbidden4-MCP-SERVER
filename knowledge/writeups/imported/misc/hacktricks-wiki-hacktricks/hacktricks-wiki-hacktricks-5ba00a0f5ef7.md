# 0. Basic LLM Concepts

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-685EFE0D4F5B42E9`
> Repository: HackTricks-wiki/hacktricks
> Original path: src/AI/AI-llm-architecture/0.-basic-llm-concepts.md
> Source: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-llm-architecture/0.-basic-llm-concepts.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Pretraining is the foundational phase in developing a large language model (LLM) where the model is exposed to vast and diverse amounts of text data. During this stage, the LLM learns the fundamental structures, patterns, and nuances of language, including grammar, vocabulary, syntax, and contextual relationships. By processing this extensive data, the model acquires a broad understanding of language and general world knowledge. This comprehensive base enables the LLM to generate coherent and contextually relevant text. Subsequently, this pretrained model can undergo fine-tuning, where it is further trained on specialized datasets to adapt its capabilities for specific tasks or domains, enha

## Concept

{{#include ../../banners/hacktricks-training.md}}

## Objective

Reproduce the documented solution for 0. Basic LLM Concepts and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Main LLM components
- Creating Tensors in PyTorch
- Tensor Data Types
- Tensor Data Types (command 2)

## Tools

python

## Phases

### analysis: Main LLM components

An LLM is usually characterized by its architecture and training configuration. These are the common components involved in training one:[[1]](#references)[[2]](#references) Parameters: Parameters are the learnable weights and biases in the neural network. These are the numbers that the training process adjusts to minimize the loss function and improve the model's performance on the task. LLMs usually use millions of parameters. Context Length: This is the maximum length of each sentence used to

Documented artifact:
GPT_CONFIG_124M = {
    "vocab_size": 50257,  // Vocabulary size of the BPE tokenizer
    "context_length": 1024, // Context length
    "emb_dim": 768,       // Embedding dimension
    "n_heads": 12,        // Number of attention heads
    "n_layers": 12,       // Number of layers
    "drop_rate": 0.1,     // Dropout rate: 10%
    "qkv_bias": False     // Query-Key-Value bias
}

### analysis: Creating Tensors in PyTorch

You can create tensors using the torch.tensor function:

**Expected:** pythonCopy codeimport torch

# Scalar (0D tensor)
tensor0d = torch.tensor(1)

# Vector (1D tensor)
tensor1d = torch.tensor([1, 2, 3])

# Matrix (2D tensor)
tensor2d = torch.tensor([[1, 2],
                         [3, 4]])

# 3D Tensor
tensor3d = torch.tensor([[[1, 2], [3, 4]],
                         [[5, 6], [7, 8]]])

### analysis: Tensor Data Types

PyTorch tensors can store data of various types, such as integers and floating-point numbers. You can check a tensor's data type using the .dtype attribute: Tensors created from Python integers are of type torch.int64. Tensors created from Python floats are of type torch.float32. To change a tensor's data type, use the .to() method:

```python
tensor1d = torch.tensor([1, 2, 3])
print(tensor1d.dtype)  # Output: torch.int64
```

### analysis: Tensor Data Types (command 2)

PyTorch tensors can store data of various types, such as integers and floating-point numbers. You can check a tensor's data type using the .dtype attribute: Tensors created from Python integers are of type torch.int64. Tensors created from Python floats are of type torch.float32. To change a tensor's data type, use the .to() method:

```python
float_tensor = tensor1d.to(torch.float32)
print(float_tensor.dtype)  # Output: torch.float32
```

### analysis: Implementing Automatic Differentiation in PyTorch

Now, let's see how PyTorch automates this process. Output:

```python
pythonCopy codeimport torch
import torch.nn.functional as F

# Define input and target
x = torch.tensor([1.1])
y = torch.tensor([1.0])

# Initialize weights with requires_grad=True to track computations
w = torch.tensor([2.2], requires_grad=True)
b = torch.tensor([0.0], requires_grad=True)

# Forward pass
z = x * w + b
a = torch.sigmoid(z)
loss = F.binary_cross_entropy(a, y)

# Backward pass
loss.backward()

# Gradients
print("Gradient w.r.t w:", w.grad)
print("Gradient w.r.t b:", b.grad)
```

### analysis: Implementing Automatic Differentiation in PyTorch (command 2)

Now, let's see how PyTorch automates this process. Output:

Documented artifact:
cssCopy codeGradient w.r.t w: tensor([-0.0898])
Gradient w.r.t b: tensor([-0.0817])

### analysis: **4. PyTorch Implementation**

PyTorch simplifies this process with its autograd engine. In this code: Forward Pass: Computes the outputs of the network. Backward Pass: loss.backward() computes the gradients of the loss with respect to all parameters. Parameter Update: optimizer.step() updates the parameters based on the computed gradients.

```python
import torch
import torch.nn as nn
import torch.optim as optim

# Define a simple neural network
class SimpleNet(nn.Module):
    def __init__(self):
        super(SimpleNet, self).__init__()
        self.fc1 = nn.Linear(10, 5)  # Input layer to hidden layer
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(5, 1)   # Hidden layer to output layer
        self.sigmoid = nn.Sigmoid()

    def forward(self, x):
        h = self.relu(self.fc1(x))
        y_hat = self.sigmoid(self.fc2(h))
        return y_hat

# Instantiate the network
net = SimpleNet()

# Define loss function and optimizer
criterion = nn.BCELoss()
optimizer = optim.SGD(net.parameters(), lr=0.01)

# Sample data
inputs = torch.randn(1, 10)
labels = torch.tensor([1.0])

# Training loop
optimizer.zero_grad()          # Clear gradients
outputs = net(inputs)          # Forward pass
loss = criterion(outputs, labels)  # Compute loss
loss.backward()                # Backward pass (compute gradients)
optimizer.step()               # Update parameters

# Accessing gradients
for name, param in net.named_parameters():
    if param.requires_grad:
        print(f"Gradient of {name}: {param.grad}")
```

**Expected:** outputs of the network.

## Source

- Repository: `HackTricks-wiki/hacktricks`
- Path: `src/AI/AI-llm-architecture/0.-basic-llm-concepts.md`
- Commit: `fa80fac5c88b43a9f461fcf47f4fe5962178e48e`
- URL: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-llm-architecture/0.-basic-llm-concepts.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
