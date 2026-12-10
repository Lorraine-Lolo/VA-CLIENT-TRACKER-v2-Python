import csv
def read_dictionary(filename, key_column_index):
    dictionary = {}

    try:
        with open(filename, "rt") as csv_file:
            reader = csv.reader(csv_file)
            next(reader)

            for row in reader:
                if len(row) != 0:
                    key = row[key_column_index]
                    dictionary[key] = row

    except FileNotFoundError as not_found_err:
        print(f"Error: missing file {filename}")
        print(not_found_err)
    return dictionary
 
def read_clients(filename):
    with open(filename) as file:
        reader = csv.DictReader(file)
        clients = list(reader)
        return clients

def read_tasks(filename):
    with open(filename) as file:
        reader = csv.DictReader(file)
        tasks = list(reader)
        return tasks

def calculate_billable_amount(client, task):
    hourly_rate = float(client["hourly_rate"])
    hours = float(task["hours"])
    return hourly_rate * hours

def calculate_total_hours(tasks):
    total_hours = 0
    for task in tasks:
        total_hours = total_hours + float(task["hours"])
    return total_hours

def calculate_total_emails(clients):
    total_emails = 0
    for client in clients:
        total_emails = total_emails + float(client["emails_sent"])
    return total_emails

def main():
    clients = read_clients("clients.csv")
    print(clients)

    tasks = read_tasks("tasks.csv")
    print(tasks)
    print(calculate_billable_amount (clients[0], tasks[0]))
    print(calculate_total_hours(tasks))
    print(calculate_total_emails(clients))

if __name__ == "__main__":
    main()
