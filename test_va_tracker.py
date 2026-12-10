from va_tracker import read_clients, read_tasks, calculate_billable_amount, read_dictionary, calculate_total_hours, calculate_total_emails

def  test_calculate_billable_amount():
    clients = read_clients("clients.csv")
    tasks = read_tasks("tasks.csv")
    result1 = calculate_billable_amount(clients[0], tasks[0])
    result2 = calculate_billable_amount(clients[1], tasks[1])
    assert result1 == 375.0
    assert result2 == 1200.0

def  test_calculate_billable_amount_second_client():
    clients = read_clients("clients.csv")
    tasks = read_tasks("tasks.csv")
    result1 = calculate_billable_amount(clients[1], tasks[1])
    result2 = calculate_billable_amount(clients[2], tasks[2])
    assert result1 == 1200.0
    assert result2 == 1125.0

def  test_calculate_billable_amount_third_client():
    clients = read_clients("clients.csv")
    tasks = read_tasks("tasks.csv")
    result1 = calculate_billable_amount(clients[2], tasks[2])
    result2 = calculate_billable_amount(clients[0], tasks[0])
    assert result1 == 1125.0
    assert result2 == 375.0

def  test_read_dictionary():
    clients = read_dictionary("clients.csv", 0)
    tasks = read_dictionary("tasks.csv", 0)
    assert clients["123"][1].strip() == "Hope Emeye"
    assert clients["456"][3].strip() == "150"
    assert tasks["500"][2].strip() == "Reply to emails"
