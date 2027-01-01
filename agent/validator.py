"""Structural validation; semantic and physics checks remain advisory."""
FIELDS = ("action", "camera", "continuity", "audio")

def validate(result, expected):
    if not isinstance(result, dict):
        return ["Expected a JSON object"]
    errors = []
    for field in ("setup", "prompt"):
        if not isinstance(result.get(field), str) or not result[field].strip():
            errors.append(f"Missing {field}")
    segments = result.get("segments")
    if not isinstance(segments, list) or len(segments) != len(expected):
        return errors + ["Incorrect segment count"]
    for i, (actual, target) in enumerate(zip(segments, expected)):
        if not isinstance(actual, dict):
            errors.append(f"Segment {i}: expected object")
            continue
        for key in ("start", "end"):
            value = actual.get(key)
            if type(value) not in (int, float) or value != target[key]:
                errors.append(f"Segment {i}: incorrect {key}")
        for key in FIELDS:
            if not isinstance(actual.get(key), str) or not actual[key].strip():
                errors.append(f"Segment {i}: missing {key}")
    return errors
