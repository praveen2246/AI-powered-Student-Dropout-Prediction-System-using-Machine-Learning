import csv
import random

def generate_data(num_rows=200):
    header = ['attendance', 'gpa', 'backlogs', 'family_income', 'dropout']
    data = []

    for _ in range(num_rows):
        # Generate independent variables
        attendance = random.uniform(30, 100)
        # GPA on a 10.0 scale. 
        # Correlate GPA slightly with attendance (just a bit of noise)
        gpa = random.uniform(4, 10)
        if attendance < 60:
            gpa = random.uniform(0, 6) # Lower GPA if attendance is poor
        
        backlogs = 0
        rand_val = random.random()
        if rand_val < 0.3:
            backlogs = random.randint(1, 4)
        elif rand_val < 0.1: # rare cases of high backlogs
            backlogs = random.randint(5, 8)
            
        family_income = random.randint(20000, 200000) # Annual income in some currency logic
        
        # Dropout Logic (Probabilistic)
        dropout_prob = 0.0
        
        # Attendance factor
        if attendance < 50:
            dropout_prob += 0.4
        elif attendance < 75:
            dropout_prob += 0.1
            
        # Backlog factor
        if backlogs > 3:
            dropout_prob += 0.4
        elif backlogs > 0:
            dropout_prob += 0.1
            
        # GPA factor
        if gpa < 4.0:
            dropout_prob += 0.3
        elif gpa < 6.0:
            dropout_prob += 0.1
            
        # Income factor (Lower income -> slightly higher risk)
        if family_income < 40000:
            dropout_prob += 0.1
            
        # Cap probability
        dropout_prob = min(dropout_prob, 0.95)
        
        # Determine dropout
        dropout = 1 if random.random() < dropout_prob else 0
        
        # Format values
        row = [
            round(attendance, 2),
            round(gpa, 2),
            backlogs,
            family_income,
            dropout
        ]
        data.append(row)

    return header, data

def main():
    filepath = 'student_dropout_data.csv'
    header, rows = generate_data(300)
    
    with open(filepath, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)
    print(f"Generated {len(rows)} rows to {filepath}")

if __name__ == '__main__':
    main()
