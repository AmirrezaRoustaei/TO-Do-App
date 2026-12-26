def validate_task_data(data, partial=False):
    if not isinstance(data, dict):
        raise ValueError("بدنه درخواست باید JSON object باشد.")

    allowed = {"title", "description", "completed", "priority"}
    if set(data) - allowed:
        raise ValueError("فیلد غیرمجاز در درخواست وجود دارد.")

    result = {}
    if "title" in data:
        if not isinstance(data["title"], str):
            raise ValueError("عنوان باید متن باشد.")
        value = data["title"].strip()
        if not 2 <= len(value) <= 100:
            raise ValueError("عنوان باید بین ۲ تا ۱۰۰ نویسه باشد.")
        result["title"] = value
    elif not partial:
        raise ValueError("عنوان وظیفه الزامی است.")

    if "description" in data:
        if not isinstance(data["description"], str):
            raise ValueError("توضیحات باید متن باشد.")
        result["description"] = data["description"].strip()

    if "completed" in data:
        if not isinstance(data["completed"], bool):
            raise ValueError("وضعیت باید Boolean باشد.")
        result["completed"] = data["completed"]

    if "priority" in data:
        if data["priority"] not in ("Low", "Medium", "High"):
            raise ValueError("اولویت باید Low، Medium یا High باشد.")
        result["priority"] = data["priority"]

    return result
