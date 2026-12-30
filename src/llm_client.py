
import time
import random
from groq import RateLimitError


def call_with_retry(api_call, max_retries=3):

    for attempt in range(max_retries + 1):

        try:
            return api_call()

        except RateLimitError:

            if attempt == max_retries:
                raise

            wait_time = (2 ** attempt) + random.uniform(0, 0.5)

            print(f"Rate limit reached. Retrying in {wait_time:.2f} seconds...")

            time.sleep(wait_time)
