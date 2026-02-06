import pandas as pd
#1.load a csv file
def load(file_path):
    try:
        data=pd.read_csv(file_path)
        if data.empty:
            print(f"No data in {file_path}  file: ")
            return None
    
    except FileNotFoundError:
        print("File not found please check the file path")
    except pd.errors.ParserError:
        print("Invalid CSV File")

    except Exception as e:
        print(f"Error found:{e}")
        return None
    return data
    
#2.Display basic information
def summary(data):
    print("\n Data summary:")
    
    print(f"columns name{list(data.columns)}")
    print("columan data types:")
    print(data.dtypes)
    print("fist five rows\n")
    print(data.head())

#3.Analyze the column
def analyze_column(data):
    column_name=input("Enter the column name to analyze")
    if(column_name not  in data.columns):
        print("column not found in data")
        return 
    col=data[column_name]
    print(f"\nAnalysis of column:{column_name}")
    if pd.api.types.is_numeric_dtype(col):
        print(f"Mean:{col.mean()}")
        print(f"Median :{col.median()}")
        print(f"Mode:{col.mode().tolist()}")
        print(f"Min :{col.min()} Max:{col.max()}")
        print(f"Standard Deviation:{col.std()}")
    else:
        print(f"Unique values:{col.nunique()} :{col.unique()}")
        print(f"most Frequent value:{col.mode().tolist()}")

   
#4.Handle missing values:
def handle_missing_values(data):
    print("\nMissing values:")
    print(data.isnull().sum())
    
    if data.isnull().sum().sum() == 0:
        print("No missing values found in data")
        return 

    choice = input("Do you want to fill the missing values? (yes/no): ").lower()
    if choice != "yes":
        return

    value = input("Enter a value to fill the missing values (mean/median or number/text): ").strip()

    for col in data.columns:
        if data[col].isnull().sum() > 0:
            # For numeric columns
            if value.lower() == "mean" and pd.api.types.is_numeric_dtype(data[col]):
                data[col] = data[col].fillna(data[col].mean())
            elif value.lower() == "median" and pd.api.types.is_numeric_dtype(data[col]):
                data[col] = data[col].fillna(data[col].median())
            elif pd.api.types.is_numeric_dtype(data[col]):
                # Convert user input to float for numeric columns
                try:
                    num_value = float(value)
                    data[col] = data[col].fillna(num_value)
                except ValueError:
                    print(f"Invalid numeric value for column '{col}'. Skipping...")
            else:
                # For non-numeric columns
                data[col] = data[col].fillna(value)
    
    print("Missing values handled successfully!")

def main():
    file_path=input("Enter a CSV file path:")
    #calling load function to read the csv file
    data=load(file_path)
    if data is None:
        return        
    while True:

        print("1.view data summary")
        print("2.Analyze column")
        print("3.Handle missing values")
        print("4.exit")
        try:
            choice=int(input("Enter your choice!"))
        except ValueError:
            print("Invalid input enter a value 1-4")
            continue
        if choice==1:
                summary(data)
        elif(choice==2):
                analyze_column(data)
        elif choice==3:
            handle_missing_values(data)
        elif choice==4:
            print("Program Exeted!")
            break
        else:
            print("Invalid choice")
if __name__=="__main__":
    main()