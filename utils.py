import ast


def parse_value(value):
    if isinstance(value, str):
        try:
            return ast.literal_eval(value)
        except (ValueError, SyntaxError):
            return value
    return value


def normalize_output(value):
    if isinstance(value, list) and value and isinstance(value[0], list):
        return sorted([sorted(item) for item in value])
    if isinstance(value, list):
        return sorted(value)
    return value


def outputs_equal(actual, expected):
    expected = parse_value(expected)
    if actual == expected:
        return True
    return normalize_output(actual) == normalize_output(expected)


def run_function(code, function_name, inputs):
    namespace = {}
    exec(code, namespace)
    function = namespace[function_name]
    return function(*inputs)


def format_test_result(sample_input, expected, output, passed):
    status = "Passed" if passed else "Failed"
    icon = "🟢" if passed else "🔴"
    return f"""Input:
{sample_input}

Expected:
{expected}

Your Output:
{output}

{icon} {status}
"""
