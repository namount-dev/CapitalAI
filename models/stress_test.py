# -*- coding: utf-8 -*-
"""
Created on Wed Jun 17 12:55:56 2026

@author: namou
"""

# models/stress_test.py
import pandas as pd

def apply_credit_stress(bank_df, scenarios_df, scenario_id):
    bank_df = bank_df.copy()
    scen = scenarios_df.set_index("scenario_id").loc[scenario_id]

    bank_df["pd_stressed"] = (bank_df["prob_default"] * (1 + scen["prob_default_shock"])).clip(0, 1)
    bank_df["lgd_stressed"] = (bank_df["loss_given_default"] * (1 + scen["lgd_shock"])).clip(0, 1)

    bank_df["expected_loss_base"] = bank_df["exposure_ead"] * bank_df["prob_default"] * bank_df["loss_given_default"]
    bank_df["expected_loss_stressed"] = bank_df["exposure_ead"] * bank_df["pd_stressed"] * bank_df["lgd_stressed"]
    bank_df["delta_expected_loss"] = bank_df["expected_loss_stressed"] - bank_df["expected_loss_base"]
    return bank_df

def apply_insurance_stress(ins_df, scenarios_df, scenario_id):
    ins_df = ins_df.copy()
    scen = scenarios_df.set_index("scenario_id").loc[scenario_id]

    ins_df["claims_base"] = ins_df["gwp"] * ins_df["loss_ratio"]
    ins_df["claims_stressed"] = ins_df["claims_base"] * (1 + scen["insurance_claim_shock"])
    ins_df["delta_claims"] = ins_df["claims_stressed"] - ins_df["claims_base"]
    return ins_df