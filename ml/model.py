import torch.nn as nn


class IncomeNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(5, 32), #[age, education_num, capital_gain, capital_loss, hours_per_week]
            nn.ReLU(),
            nn.Linear(32, 16),
            nn.ReLU(),
            nn.Linear(16, 1), #logits
        )
        
    def forward(self, x):   
        return self.net(x)
    