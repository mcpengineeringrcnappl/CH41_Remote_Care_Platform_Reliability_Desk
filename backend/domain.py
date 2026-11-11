"""Chapter 41 domain computation; owned by this backend."""
import hashlib
import ipaddress
import json
import re
import statistics
import time
from collections import deque
from datetime import datetime, timezone
from urllib.parse import urlsplit
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from jsonschema import Draft202012Validator

def result(summary, facts, allowed=True, patch=None):
    return {'allowed': bool(allowed), 'summary': summary, 'facts': facts, 'proposed_patch': patch or {}}

def evaluate(record, parameters):
    data = record['data']
    burn = data['error_rate'] / (1 - data['slo'])
    trace = parameters.get('trace', 'opaque-trace-demo')
    safe = not re.search('(patient|email|ssn|@)', trace, re.I)
    return result('Synthetic reliability signal linked to a reviewed runbook without patient telemetry.', {'incident': data['incident'], 'budget_burn': round(burn, 2), 'alert': burn > 2, 'trace_reference': trace if safe else '[REJECTED]', 'runbook': data['runbook'], 'patient_identifiers_allowed': False}, safe, {'runbook_step': 'reviewed'})
