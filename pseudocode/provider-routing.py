"""Pseudocódigo documental del fallback multi-proveedor."""


PROVIDERS = ["nvidia", "groq", "openrouter"]


def classify(messages, schema):
    attempts = 0
    failures = []

    for provider in configured(PROVIDERS):
        if circuit_is_open(provider):
            continue
        if attempts >= global_attempt_budget():
            break

        attempts += 1
        try:
            response = call_with_timeout(provider, messages, schema)
            return validate_same_contract_for_every_provider(response)
        except TemporaryProviderFailure as error:
            record_failure(provider, error.code)
            failures.append((provider, error.code))
        except NonRetryableFailure:
            raise

    raise AllProvidersFailed(redact(failures))
