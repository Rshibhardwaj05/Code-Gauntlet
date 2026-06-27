import sqlite3

conn = sqlite3.connect("codegauntlet.db")
cursor = conn.cursor()

# Two Sum
cursor.execute(
    """
    UPDATE problems
    SET
        example_input=?,
        example_output=?,
        explanation=?,
        constraints=?,
        function_name=?,
        sample_input=?,
        sample_output=?,
        hidden_testcases=?
    WHERE id=1
    """,
    (
        "nums=[2,7,11,15], target=9",
        "[0,1]",
        "nums[0] + nums[1] = 9",
        "2 <= nums.length <= 10^4",
        "twoSum",
        "[2,7,11,15],9",
        "[0,1]",
        '[[[2,7,11,15],9,[0,1]],[[3,2,4],6,[1,2]]]'
    )
)

# Reverse String
cursor.execute(
    """
    UPDATE problems
    SET
        example_input=?,
        example_output=?,
        explanation=?,
        constraints=?,
        function_name=?,
        sample_input=?,
        sample_output=?,
        hidden_testcases=?
    WHERE id=2
    """,
    (
        's="hello"',
        '"olleh"',
        'Reverse every character.',
        '1 <= s.length <= 10^5',
        'reverseString',
        'hello',
        'olleh',
        '[["hello","olleh"],["world","dlrow"],["python","nohtyp"]]'
    )
)

# Valid Parentheses
cursor.execute(
    """
    UPDATE problems
    SET
        example_input=?,
        example_output=?,
        explanation=?,
        constraints=?,
        function_name=?,
        sample_input=?,
        sample_output=?,
        hidden_testcases=?
    WHERE id=3
    """,
    (
        's="()[]{}"',
        'true',
        'Every opening bracket has a matching closing bracket.',
        '1 <= s.length <= 10^4',
        'isValid',
        '()[]{}',
        'true',
        '[["()",True],["([)]",False],["()[]{}",True]]'
    )
)

conn.commit()
conn.close()

print("Problems updated!")