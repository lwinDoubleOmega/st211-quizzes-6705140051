def charge_with_retry(gateway, amount, max_attempts=3):
    if max_attempts < 1:
        raise ValueError("At least one attempt is required")

    for attempt in range(1, max_attempts + 1):
        try:
            return gateway.charge(amount)
        except ConnectionError:
            if attempt == max_attempts:
                raise
