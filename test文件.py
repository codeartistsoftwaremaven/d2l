import torch
print(torch.__version__)          # 应显示含 `+cuxxx` 的版本（如 2.1.0+cu121）
print(torch.cuda.is_available())  # 应输出 True
print(torch.cuda.get_device_name(0))  # 显示 GPU 型号（如 "NVIDIA GeForce RTX 3090"）

