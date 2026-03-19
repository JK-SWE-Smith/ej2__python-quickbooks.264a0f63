def build_where_clause(**kwargs):
    where_clause = ""

    if len(kwargs) > 0:
        where = []

        for key, value in kwargs.items():
            if isinstance(value, str):
                where.append("{0} = '{1}'".format(key, value.replace(r"'", r"\'")))
            else:
                where.append("{0} = {1}".format(key, value))

        where_clause = " AND ".join(where)

    return where_clause


def build_choose_clause(choices, field):
    """TODO: Implement this function"""
    if not choices:
        return ""
    
    # Convert choices to a list if it's not already (handle tuple, set, etc.)
    if isinstance(choices, (list, tuple)):
        choices_list = list(choices)
    elif isinstance(choices, set):
        choices_list = list(choices)
    else:
        choices_list = [choices]
    
    # Build the choice values with proper string escaping
    formatted_choices = []
    for choice in choices_list:
        if isinstance(choice, str):
            # Escape single quotes similar to build_where_clause
            formatted_choices.append("'{0}'".format(choice.replace(r"'", r"\'")))
        else:
            formatted_choices.append(str(choice))
    
    # Build the CHOOSE clause (SQL Server's CHOOSE is 1-indexed)
    choices_str = ", ".join(formatted_choices)
    
    return "CHOOSE({0}, {1})".format(field, choices_str)
