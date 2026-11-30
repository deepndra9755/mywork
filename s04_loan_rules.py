"""Session 4: loan_rules.py — YOUR file

Picks up where Session 3 left off. clean_text.py cleaned and masked a raw
message; this module decides whether the applicant behind that message
qualifies for a loan. New tools this time: functions with default
arguments, a dataclass to hold the applicant's fields, type hints on every
signature, and two custom exceptions for two different kinds of "no".

Fill in each function body. Run the checkpoint with:
    uv run pytest tests/test_s04.py
"""

from dataclasses import dataclass


class InvalidApplicantError(Exception):
    """The applicant record itself is unusable (bad data, not a credit decision)."""


class LoanRejectedError(Exception):
    """The applicant record is fine, but does not qualify for the loan."""


@dataclass
class Applicant:
    name: str
    monthly_income: float
    existing_emi: float
    credit_score: int
    requested_emi: float


def validate_applicant(a: Applicant, min_credit_score: int = 650) -> None:
    """Validate applicant data."""

    if a.monthly_income is None or a.monthly_income <= 0:
        raise InvalidApplicantError("Monthly income must be positive")

    if a.credit_score is None or not 0 <= a.credit_score <= 800:
        raise InvalidApplicantError("Credit score must be between 0 and 800")

    if a.existing_emi is None or a.existing_emi < 0:
        raise InvalidApplicantError("Existing EMI cannot be negative")

    if a.requested_emi is None or a.requested_emi < 0:
        raise InvalidApplicantError("Requested EMI cannot be negative")


def foir(a: Applicant) -> float:
    """Fixed Obligation to Income Ratio: total EMI load divided by income."""
    validate_applicant(a,a.credit_score)
    total=a.existing_emi+a.requested_emi
    return round(total / a.monthly_income, 1)

def check_eligibility(a: Applicant, min_credit_score: int = 650, max_foir: float = 0.5) -> str:
    """Validate the record, then decide. Raises LoanRejectedError on a "no"."""  
    validate_applicant(a)
    foir_val = foir(a)
    if a.credit_score>=min_credit_score and foir_val<max_foir: 
      return True
    else:
        raise LoanRejectedError()

      


def safe_check(a: Applicant) -> str:
    """Never raises. Turns any rejection or bad record into one friendly line."""
    try :
     if check_eligibility(applicant):
        return f"{applicant.name} you are eligible for loan"
     else:
      return f"application is not eligible"
    except Exception as a:
        return f"{applicant.name} you are not eligible for loan"


    


def summarise(applicants: list[Applicant]) -> dict[str, int]:
    """Count how many applicants in the list were approved, rejected, or invalid."""
    pass   # YOU: replace this line


APPLICANTS = [
    Applicant("Ravi", monthly_income=80000, existing_emi=10000, credit_score=720, requested_emi=15000),
    Applicant("Meera", monthly_income=40000, existing_emi=5000, credit_score=600, requested_emi=20000),
    Applicant("Zoya", monthly_income=0, existing_emi=0, credit_score=700, requested_emi=10000),
]

if __name__ == "__main__":
    for applicant in APPLICANTS:
        print(safe_check(applicant))
    # print(summarise(APPLICANTS))
