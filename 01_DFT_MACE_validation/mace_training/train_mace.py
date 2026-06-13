"""
train_mace.py
Trains a MACE interatomic potential using DFT data and saves to models/.
"""

import os
import yaml
import torch
from mace import data, tools, training

def main():
    # Load configuration
    with open("mace_config.yaml", "r") as f:
        cfg = yaml.safe_load(f)
    
    # Load dataset (DFT energies and forces)
    dataset = data.load_dataset(cfg["data"]["train_file"], cfg["data"]["valid_file"])
    
    # Build MACE model
    model = tools.MACE(
        r_max=cfg["model"]["r_max"],
        num_channels=cfg["model"]["num_channels"],
        max_ell=cfg["model"]["max_ell"],
        correlation=cfg["model"]["correlation"],
        num_interactions=cfg["model"]["num_interactions"],
        device="cuda" if torch.cuda.is_available() else "cpu"
    )
    
    # Trainer
    trainer = training.Trainer(
        model=model,
        train_loader=dataset.train_loader,
        valid_loader=dataset.valid_loader,
        optimizer=torch.optim.Adam(model.parameters(), lr=cfg["training"]["lr"]),
        loss_fn=training.EnergyForcesLoss(energy_weight=cfg["training"]["energy_weight"]),
        scheduler=torch.optim.lr_scheduler.ReduceLROnPlateau(optimizer, patience=10),
        log_dir="logs",
        checkpoint_dir="checkpoints"
    )
    
    trainer.train(n_epochs=cfg["training"]["epochs"])
    
    # Create models directory if it doesn't exist
    os.makedirs("models", exist_ok=True)
    
    # Save final model inside models/
    torch.save(model.state_dict(), "models/mace_final.model")
    print("Training complete. Model saved as mace_training/models/mace_final.model")

if __name__ == "__main__":
    main()