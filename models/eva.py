# -*- coding: utf-8 -*-
"""
Created on Wed Jun 17 12:55:16 2026

@author: namou
"""

# models/eva.py
import pandas as pd

def compute_eva(df, nopat_col="nopat", capital_col="capital_employed", wacc=0.08):
    """
    EVA = NOPAT - WACC * Capital employé
    """
    df = df.copy()
    df["capital_charge"] = df[capital_col] * wacc
    df["eva"] = df[nopat_col] - df["capital_charge"]
    return df

def estimate_nopat_from_insurance(df,
                                  premium_col="gwp",
                                  loss_ratio_col="loss_ratio",
                                  expense_ratio_col="expense_ratio",
                                  investment_yield_col="investment_yield",
                                  capital_col="solvency_capital_requirement",
                                  tax_rate=0.25):
    df = df.copy()
    df["claims"] = df[premium_col] * df[loss_ratio_col]
    df["expenses"] = df[premium_col] * df[expense_ratio_col]
    df["technical_result"] = df[premium_col] - df["claims"] - df["expenses"]
    df["investment_result"] = df[capital_col] * df[investment_yield_col]
    df["ebit"] = df["technical_result"] + df["investment_result"]
    df["tax"] = df["ebit"].clip(lower=0) * tax_rate
    df["nopat"] = df["ebit"] - df["tax"]
    df["capital_employed"] = df[capital_col]
    return df