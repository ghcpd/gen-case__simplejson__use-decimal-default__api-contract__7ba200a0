"""Implementation of RawJSON
"""


class RawJSON(object):
    """Wrap an encoded JSON document for direct embedding in the output.

    The *encoded_json* string is validated for syntactic correctness at
    construction time so that malformed content cannot silently produce
    invalid JSON output.
    """
    def __init__(self, encoded_json):
        # Validate that encoded_json is syntactically valid JSON.
        # Import here to avoid circular imports at module level.
        from .decoder import JSONDecoder
        try:
            JSONDecoder().decode(encoded_json)
        except ValueError:
            raise ValueError(
                "RawJSON value is not valid JSON: %r" % (encoded_json,))
        self.encoded_json = encoded_json
