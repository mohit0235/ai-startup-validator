"""
AI Startup Validator — Unit Tests
==================================
Run with:  cd backend && venv\\Scripts\\pytest tests/ -v

These 4 tests verify:
  1. AI modules return structurally correct output
  2. Revenue math is deterministically accurate
  3. All AI response schemas contain required keys
  4. Full auth flow (register → login → JWT) works end-to-end
"""
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.ai_engine.workflows import (
    run_failure_simulator,
    run_contradiction_engine,
    run_complexity_estimator,
    run_revenue_stress_tester,
)

client = TestClient(app)

# ─────────────────────────────────────────────────────────────
# TEST 1: Failure Simulator returns correct structure
# ─────────────────────────────────────────────────────────────
def test_failure_simulator_returns_scenarios():
    """
    The failure simulator must always return a dict with a 'scenarios' list.
    Each scenario must have the three required fields.
    """
    result = run_failure_simulator("An AI SaaS for dog walkers")

    # Must be a dict with 'scenarios' key
    assert isinstance(result, dict), "Result must be a dictionary"
    assert "scenarios" in result, "Result must contain 'scenarios' key"
    assert len(result["scenarios"]) > 0, "Must return at least one scenario"

    # Each scenario must have all 3 required fields
    for scenario in result["scenarios"]:
        assert "scenario" in scenario, "Each item must have a 'scenario' field"
        assert "trigger" in scenario,  "Each item must have a 'trigger' field"
        assert "mitigation" in scenario, "Each item must have a 'mitigation' field"
        assert len(scenario["scenario"]) > 5, "Scenario text must not be empty"


# ─────────────────────────────────────────────────────────────
# TEST 2: Revenue math is deterministically correct
# ─────────────────────────────────────────────────────────────
def test_revenue_math_is_correct():
    """
    The LTV:CAC ratio must be calculated by Python (not the AI).
    This is a pure math test — the ratio must always be LTV / CAC.
    Mock mode uses: CAC=$180, LTV=$1260, Churn=3.2%
    Expected ratio: 1260 / 180 = 7.0
    """
    result = run_revenue_stress_tester("Generic SaaS idea")

    assert "math_analysis" in result
    assert "ai_assumptions" in result

    math = result["math_analysis"]
    assumptions = result["ai_assumptions"]

    # Verify the ratio is mathematically accurate
    expected_ratio = round(assumptions["estimated_ltv_usd"] / assumptions["estimated_cac_usd"], 2)
    assert math["ltv_to_cac_ratio"] == expected_ratio, (
        f"Math error: expected {expected_ratio}, got {math['ltv_to_cac_ratio']}"
    )

    # A 7.0 ratio should be marked Healthy
    assert math["survivability_score"] == "Healthy", (
        f"LTV:CAC of 7.0 should be 'Healthy', got '{math['survivability_score']}'"
    )


# ─────────────────────────────────────────────────────────────
# TEST 3: Contradiction Engine and Complexity Estimator have all required keys
# ─────────────────────────────────────────────────────────────
def test_ai_schemas_have_required_keys():
    """
    Every AI module must return its full expected schema.
    Missing keys would cause frontend rendering to silently break.
    """
    # Contradiction Engine
    contradiction = run_contradiction_engine("B2B HR software idea")
    assert "stakeholders" in contradiction
    assert "incentives" in contradiction
    assert "contradictions" in contradiction
    assert isinstance(contradiction["stakeholders"], list)
    assert isinstance(contradiction["contradictions"], list)
    assert len(contradiction["contradictions"]) > 0, "Must return at least one contradiction"

    # Complexity Estimator
    complexity = run_complexity_estimator("B2B HR software idea")
    assert "epics" in complexity
    assert "total_score" in complexity
    assert "technical_bottleneck" in complexity
    assert isinstance(complexity["epics"], list)
    assert len(complexity["epics"]) > 0, "Must return at least one epic"
    assert complexity["total_score"] > 0, "Total score must be positive"

    # Each epic must have its own required fields
    for epic in complexity["epics"]:
        assert "name" in epic
        assert "description" in epic
        assert "complexity_score" in epic
        assert 1 <= epic["complexity_score"] <= 10, "Complexity score must be between 1 and 10"


# ─────────────────────────────────────────────────────────────
# TEST 4: Full Auth Flow — Register → Login → Get JWT
# ─────────────────────────────────────────────────────────────
def test_auth_register_and_login_returns_jwt():
    """
    Tests the complete authentication pipeline:
      1. Register a new user → should return 200
      2. Login with same credentials → should return a JWT access token
      3. The JWT must be a non-empty string starting with a valid format
    """
    import uuid
    # Use a unique email each run so tests don't clash
    unique_email = f"testuser_{uuid.uuid4().hex[:8]}@example.com"
    password = "securepassword123"

    # Step 1: Register
    register_response = client.post(
        "/api/v1/auth/register",
        json={"email": unique_email, "password": password}
    )
    assert register_response.status_code == 200, (
        f"Registration failed: {register_response.json()}"
    )

    # Step 2: Login
    login_response = client.post(
        "/api/v1/auth/login",
        data={"username": unique_email, "password": password}
    )
    assert login_response.status_code == 200, (
        f"Login failed: {login_response.json()}"
    )

    token_data = login_response.json()

    # Step 3: Validate JWT structure
    assert "access_token" in token_data, "Response must contain 'access_token'"
    assert "token_type" in token_data, "Response must contain 'token_type'"
    assert token_data["token_type"] == "bearer"
    assert isinstance(token_data["access_token"], str)
    assert len(token_data["access_token"]) > 20, "JWT token must be a substantial string"
    # JWT tokens are 3 dot-separated base64 segments
    parts = token_data["access_token"].split(".")
    assert len(parts) == 3, "JWT must have 3 parts separated by dots (header.payload.signature)"
