"""Public request/response contract of the fraud inference API (Pydantic v2).
Type/structure + DEFINITIONAL bounds only (month 1-12, flags 0/1, non-negative
amounts/counts). Unseen categories are NOT rejected: the preprocessor zero-encodes them
exactly like the training OneHotEncoder(handle_unknown="ignore") - see preprocessing.py."""
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field

EXAMPLE = {"Diagnosis_Code": "J18.9", "Procedure_Code": "71046", "Insurance_Type": "Medicaid", "Visit_Type": "Outpatient", "Provider_Specialty": "General Practice", "Patient_State": "TX", "Claim_Amount": 6.982825645029116, "Approved_Amount": 6.274479495459582, "Number_of_Claims_Per_Provider_Monthly": 69.0, "Length_of_Stay": 5.0, "Chronic_Condition_Flag": 0.0, "Prior_Visits_12m": 3.0, "Hist_Pct_Fast_Claims": 0.28, "Hist_Mean_Lag": 14.44, "Hist_Lag_Std": 9.811048194085414, "Current_vs_Hist_Mean_Diff": -9.44, "Current_Speed_Z_Score": -0.9621795950299116, "Submission_Month": 9.0, "Is_Submission_Weekend": 1.0}


class FraudRecord(BaseModel):
    model_config = ConfigDict(extra="forbid", json_schema_extra={"examples": [EXAMPLE]})

    Diagnosis_Code: str = Field(min_length=1, description="Diagnosis code (category validated by contract)")
    Procedure_Code: str = Field(min_length=1, description="Procedure code (category validated by contract)")
    Insurance_Type: str = Field(min_length=1, description="Insurance type, incl. 'Unknown' (contract-validated)")
    Visit_Type: str = Field(min_length=1, description="Visit type (contract-validated)")
    Provider_Specialty: str = Field(min_length=1, description="Specialty, incl. 'Unknown' (contract-validated)")
    Patient_State: str = Field(min_length=1, description="Patient state (contract-validated)")
    Claim_Amount: float = Field(ge=0, description="Claim amount in gold form: log1p-transformed (D13)")
    Approved_Amount: float = Field(ge=0, description="Approved amount in gold form: log1p-transformed (D13)")
    Number_of_Claims_Per_Provider_Monthly: float = Field(ge=0, description="Provider's monthly claim volume")
    Length_of_Stay: float = Field(ge=0, description="Length of stay (days)")
    Chronic_Condition_Flag: float = Field(ge=0, le=1, description="0/1 - binary flag")
    Prior_Visits_12m: float = Field(ge=0, description="Prior visits in the last 12 months")
    Hist_Pct_Fast_Claims: float = Field(ge=0, description="Provider's historical share of fast claims (no hard upper bound - parity)")
    Hist_Mean_Lag: float = Field(ge=0, description="Provider's historical mean claim lag (days)")
    Hist_Lag_Std: float = Field(ge=0, description="Provider's historical lag std (days)")
    Current_vs_Hist_Mean_Diff: float = Field(description="Current speed vs provider's historical mean (can be negative)")
    Current_Speed_Z_Score: float = Field(description="Current speed z-score vs provider's history (can be negative)")
    Submission_Month: float = Field(ge=1, le=12, description="1-12")
    Is_Submission_Weekend: float = Field(ge=0, le=1, description="0/1 - binary flag")


class FraudPrediction(BaseModel):
    fraud_probability: float = Field(ge=0, le=1)
    predicted_class: Literal[0, 1]
    predicted_label: Literal["fraud", "not_fraud"]
    threshold: float
    model_version: str


class BatchRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    records: list[FraudRecord] = Field(min_length=1, max_length=100)


class BatchPrediction(BaseModel):
    model_version: str
    count: int
    predictions: list[FraudPrediction]
