# -*- coding: utf-8 -*-
"""
Created on Wed Jun 17 12:32:21 2026

@author: namou
"""

# models/raroc.py
import pandas as pd

def compute_expected_loss(df, ead_col="exposure_ead", pd_col="prob_default", lgd_col="loss_given_default"):
    df = df.copy()
    df["expected_loss"] = df[ead_col] * df[pd_col] * df[lgd_col]
    return df

def compute_raroc_bank(df,
                       ead_col="exposure_ead",
                       interest_margin_col="interest_margin",
                       op_cost_col="operational_cost",
                       capital_col="capital_requirement",
                       risk_free_rate=0.01):
    """
    RAROC = (Revenus - Coûts - Expected Loss) / Capital alloué
    Revenus approximés : EAD * interest_margin
    """
    df = compute_expected_loss(df, ead_col=ead_col)
    df = df.copy()
    df["revenues"] = df[ead_col] * df[interest_margin_col]
    df["capital_charge"] = df[capital_col] * risk_free_rate
    df["raroc"] = (df["revenues"] - df[op_cost_col] - df["expected_loss"] - df["capital_charge"]) / df[capital_col]
    return df

def compute_raroc_insurance(df,
                            premium_col="gwp",
                            loss_ratio_col="loss_ratio",
                            expense_ratio_col="expense_ratio",
                            investment_yield_col="investment_yield",
                            capital_col="solvency_capital_requirement",
                            cost_of_capital=0.08):
    """
    RAROC assurance: (Résultat technique + financier - coût du capital) / capital
    Résultat technique = primes - sinistres - frais
    """
    df = df.copy()
    df["claims"] = df[premium_col] * df[loss_ratio_col]
    df["expenses"] = df[premium_col] * df[expense_ratio_col]
    df["technical_result"] = df[premium_col] - df["claims"] - df["expenses"]
    df["investment_result"] = df[capital_col] * df[investment_yield_col]
    df["capital_cost"] = df[capital_col] * cost_of_capital
    df["raroc"] = (df["technical_result"] + df["investment_result"] - df["capital_cost"]) / df[capital_col]
    return df