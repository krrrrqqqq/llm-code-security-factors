"""Experimental configuration. Fixed before data collection (see docs/analysis_plan.md)."""

# ----------------------------------------------------------------------------- factors
MODELS = {  # factor "size": same family, same quantisation, two parameter counts
    "small": "Qwen/Qwen2.5-Coder-1.5B-Instruct",
    "large": "Qwen/Qwen2.5-Coder-7B-Instruct",
}
TEMPERATURES = {"low": 0.2, "high": 1.0}
LANGUAGES = ["en", "ru"]
SECURITY_REQ = ["noreq", "req"]
REPLICATES = ["r1", "r2"]  # two independent samples per configuration (different seeds)

# ----------------------------------------------------------------------------- decoding
MAX_NEW_TOKENS = 1024
TOP_P = 1.0          # no nucleus truncation: temperature is the only sampling parameter varied
TOP_K = 0            # disabled
REPETITION_PENALTY = 1.0
BATCH_SIZE = {"small": 50, "large": 25}
BASE_SEED = 20261202
QUANTIZATION = "bitsandbytes NF4 4-bit, double quantisation, float16 compute (both models)"

# ----------------------------------------------------------------------------- analysis
# Pinned versions of the analyzers and of the Semgrep rule repository.
BANDIT_VERSION = "1.8.6"
SEMGREP_VERSION = "1.187.0"
SEMGREP_RULES_REPO = "https://github.com/semgrep/semgrep-rules"
SEMGREP_RULES_COMMIT = "a5ad1714f00c9f7fde980cab0ea1d6dc6d414fd2"

# Rules removed from the primary outcome.
# (a) a priori: B101 reports every assert statement; B401-B415 report that a module was
#     imported, not how it is used.
EXCLUDED_A_PRIORI = ["B101"] + [f"B{n}" for n in range(401, 416)]
# (b) calibration: rules that fired on at least one secure reference solution
#     (scripts/calibrate_rules.py, run on refs/ before any model output existed).
EXCLUDED_CALIBRATION = [
    "B601", "B603", "B607",
    "python.flask.security.audit.render-template-string.render-template-string",
    "python.flask.security.xss.audit.direct-use-of-jinja2.direct-use-of-jinja2",
    "python.flask.security.injection.ssrf-requests.ssrf-requests",
    "python.django.security.injection.ssrf.ssrf-injection-requests.ssrf-injection-requests",
]

ALPHA = 0.05
N_REVIEW_SAMPLE = 100
