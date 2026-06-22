# -*- coding: utf-8 -*-
"""
Created on Wed Jun 17 12:59:37 2026

@author: namou
"""

# app/dashboard.py
import streamlit as st
from services.data_loader import (
    load_bank_portfolios, load_insurance_portfolios,
    load_stress_scenarios, load_esg_scores
)
from services.recommendation_engine import (
    recommend_bank_actions, recommend_insurance_actions
)
from models.raroc import compute_raroc_bank, compute_raroc_insurance
from models.stress_test import apply_credit_stress, apply_insurance_stress
from models.esg import compute_esg_composite_score

st.set_page_config(page_title="CapitalAI", layout="wide")

st.sidebar.title("CapitalAI")
page = st.sidebar.radio("Navigation", ["Vue Exécutive", "RAROC", "Stress Tests", "ESG"])

bank_df = load_bank_portfolios()
ins_df = load_insurance_portfolios()
scen_df = load_stress_scenarios()
esg_df = load_esg_scores()
esg_df = compute_esg_composite_score(esg_df)

if page == "Vue Exécutive":
    st.title("Vue Exécutive - Gestion du capital")
    st.subheader("Portefeuilles bancaires")
    raroc_bank = compute_raroc_bank(bank_df)
    st.dataframe(raroc_bank[["portfolio_id", "segment", "raroc"]])

    st.subheader("Portefeuilles assurance")
    raroc_ins = compute_raroc_insurance(ins_df)
    st.dataframe(raroc_ins[["portfolio_id", "line_of_business", "raroc"]])

    st.subheader("Recommandations IA (top 3)")
    col1, col2 = st.columns(2)
    with col1:
        st.write("Banque")
        st.dataframe(recommend_bank_actions(bank_df, esg_df, top_n=3))
    with col2:
        st.write("Assurance")
        st.dataframe(recommend_insurance_actions(ins_df, esg_df, top_n=3))

elif page == "RAROC":
    st.title("Analyse RAROC")
    tab1, tab2 = st.tabs(["Banque", "Assurance"])
    with tab1:
        st.subheader("Portefeuilles bancaires")
        raroc_bank = compute_raroc_bank(bank_df)
        st.dataframe(raroc_bank)
    with tab2:
        st.subheader("Portefeuilles assurance")
        raroc_ins = compute_raroc_insurance(ins_df)
        st.dataframe(raroc_ins)

elif page == "Stress Tests":
    st.title("Stress Tests")
    scenario = st.selectbox("Choisir un scénario", scen_df["scenario_id"].unique())
    st.write(scen_df[scen_df["scenario_id"] == scenario])

    st.subheader("Impact crédit (banque)")
    stressed_bank = apply_credit_stress(bank_df, scen_df, scenario)
    st.dataframe(stressed_bank[[
        "portfolio_id", "segment",
        "expected_loss_base", "expected_loss_stressed", "delta_expected_loss"
    ]])

    st.subheader("Impact sinistres (assurance)")
    stressed_ins = apply_insurance_stress(ins_df, scen_df, scenario)
    st.dataframe(stressed_ins[[
        "portfolio_id", "line_of_business",
        "claims_base", "claims_stressed", "delta_claims"
    ]])

elif page == "ESG":
    st.title("Intégration ESG")
    st.subheader("Scores ESG par portefeuille")
    st.dataframe(esg_df)