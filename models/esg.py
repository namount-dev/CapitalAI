# -*- coding: utf-8 -*-
"""
Created on Wed Jun 17 12:56:43 2026

@author: namou
"""

# models/esg.py
import pandas as pd

def compute_esg_composite_score(df,
                                env_col="environment_score",
                                soc_col="social_score",
                                gov_col="governance_score",
                                weights=(0.4, 0.3, 0.3)):
    df = df.copy()
    w_env, w_soc, w_gov = weights
    df["esg_score"] = (w_env * df[env_col] +
                       w_soc * df[soc_col] +
                       w_gov * df[gov_col])
    return df

def esg_adjusted_raroc(raroc_df, esg_df, penalty_factor=0.0005):
    """
    Ajuste le RAROC en pénalisant les faibles scores ESG.
    Exemple simple : raroc_adj = raroc - penalty_factor * (100 - esg_score)
    """
    merged = raroc_df.merge(esg_df[["portfolio_id", "esg_score"]],
                            on="portfolio_id", how="left")
    merged["raroc_esg_adj"] = merged["raroc"] - penalty_factor * (100 - merged["esg_score"])
    return merged