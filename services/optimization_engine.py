# -*- coding: utf-8 -*-
"""
Created on Wed Jun 17 12:58:45 2026

@author: namou
"""

# services/recommendation_engine.py
import pandas as pd
from models.raroc import compute_raroc_bank, compute_raroc_insurance
from models.esg import compute_esg_composite_score, esg_adjusted_raroc

def recommend_bank_actions(bank_df, esg_df, top_n=3):
    bank_raroc = compute_raroc_bank(bank_df)
    esg = compute_esg_composite_score(esg_df)
    df = esg_adjusted_raroc(
        bank_raroc.rename(columns={"portfolio_id": "portfolio_id"}),
        esg
    )

    df["action"] = "Conserver"
    df.loc[df["raroc_esg_adj"] < 0.04, "action"] = "Réduire l'exposition"
    df.loc[df["raroc_esg_adj"] > 0.10, "action"] = "Augmenter l'exposition"
    df.loc[(df["esg_score"] < 60) & (df["raroc_esg_adj"] > 0.05), "action"] = "Améliorer ESG ou céder"

    return df.sort_values("raroc_esg_adj", ascending=False).head(top_n)

def recommend_insurance_actions(ins_df, esg_df, top_n=3):
    ins_raroc = compute_raroc_insurance(ins_df)
    esg = compute_esg_composite_score(esg_df)
    merged = ins_raroc.merge(esg, on="portfolio_id", how="left")

    merged["action"] = "Conserver"
    merged.loc[merged["raroc"] < 0.05, "action"] = "Re-pricing / Réduction business"
    merged.loc[merged["raroc"] > 0.12, "action"] = "Accélérer le développement"
    merged.loc[(merged["esg_score"] < 60) & (merged["raroc"] > 0.08), "action"] = "Plan de remédiation ESG"

    return merged.sort_values("raroc", ascending=False).head(top_n)

