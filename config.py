# -*- coding: utf-8 -*-
import os
"""
配置参数信息
"""
print(f"当前工作目录: {os.getcwd()}")
Config = {
    "model_path": "output",  # 模型保存路径
    "train_data_path": r"D:\ai学习\第七周 文本分类问题\week7 文本分类问题\week7 文本分类问题\nn_pipline\文本分类练习.csv",
    "valid_data_path":  r"D:\ai学习\第七周 文本分类问题\week7 文本分类问题\week7 文本分类问题\nn_pipline\测试类.csv",
    "vocab_path": r"D:\ai学习\第七周 文本分类问题\week7 文本分类问题\week7 文本分类问题\nn_pipline\chars.txt",
    "model_type": "bert",
    "max_length": 30,
    "hidden_size": 256,
    "kernel_size": 3,
    "num_layers": 2,
    "epoch": 5,
    "batch_size": 128,
    "pooling_style": "max",
    "optimizer": "adam",
    "learning_rate": 1e-3,
    "pretrain_model_path":r"D:\ai学习\第六周 预训练模型\week6 语言模型和预训练\下午\bert-base-chinese\bert-base-chinese",
    "seed": 42
}

