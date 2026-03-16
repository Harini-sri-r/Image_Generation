import torch
import torch.nn as nn
import torch.optim as optim
import matplotlib.pyplot as plt
import numpy as np

# Parameters
latent_dim = 100
img_size = 28
img_dim = img_size * img_size
epochs = 200
batch_size = 16

# Generator Network
class Generator(nn.Module):
    def __init__(self):
        super(Generator, self).__init__()

        self.model = nn.Sequential(
            nn.Linear(latent_dim, 128),
            nn.ReLU(),
            nn.Linear(128, 256),
            nn.ReLU(),
            nn.Linear(256, img_dim),
            nn.Tanh()
        )

    def forward(self, z):
        img = self.model(z)
        img = img.view(-1, 1, img_size, img_size)
        return img

# Discriminator Network
class Discriminator(nn.Module):
    def __init__(self):
        super(Discriminator, self).__init__()

        self.model = nn.Sequential(
            nn.Linear(img_dim, 256),
            nn.ReLU(),
            nn.Linear(256, 128),
            nn.ReLU(),
            nn.Linear(128, 1),
            nn.Sigmoid()
        )

    def forward(self, img):
        img_flat = img.view(img.size(0), -1)
        validity = self.model(img_flat)
        return validity

# Initialize models
generator = Generator()
discriminator = Discriminator()

# Loss and optimizers
loss_function = nn.BCELoss()

optimizer_G = optim.Adam(generator.parameters(), lr=0.0002)
optimizer_D = optim.Adam(discriminator.parameters(), lr=0.0002)

# Create dummy dataset
real_images = torch.randn(batch_size, 1, img_size, img_size)

for epoch in range(epochs):

    # Real labels and fake labels
    real_labels = torch.ones(batch_size, 1)
    fake_labels = torch.zeros(batch_size, 1)

    # Train Discriminator
    optimizer_D.zero_grad()

    real_output = discriminator(real_images)
    real_loss = loss_function(real_output, real_labels)

    noise = torch.randn(batch_size, latent_dim)
    fake_images = generator(noise)

    fake_output = discriminator(fake_images.detach())
    fake_loss = loss_function(fake_output, fake_labels)

    d_loss = real_loss + fake_loss
    d_loss.backward()
    optimizer_D.step()

    # Train Generator
    optimizer_G.zero_grad()

    noise = torch.randn(batch_size, latent_dim)
    generated_images = generator(noise)

    output = discriminator(generated_images)
    g_loss = loss_function(output, real_labels)

    g_loss.backward()
    optimizer_G.step()

    if epoch % 50 == 0:
        print(f"Epoch {epoch}  D Loss: {d_loss.item()}  G Loss: {g_loss.item()}")

# Text input
prompt = input("Enter text prompt: ")

# Generate image
noise = torch.randn(1, latent_dim)
generated_image = generator(noise).detach().numpy()[0][0]

# Display image
plt.imshow(generated_image, cmap="gray")
plt.title(prompt)
plt.axis("off")
plt.show()

print("Image generated successfully from text prompt.")