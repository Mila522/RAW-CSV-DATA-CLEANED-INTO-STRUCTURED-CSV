import pandas as pd

def extract(input_file):

    df = pd.read_csv(input_file)

    return df

def transform(df):
    # Normalise column names
    df.columns = df.columns.str.strip().str.lower()

    # Remove missing values and duplicates
    df = df.dropna()
    df = df.drop_duplicates()

    # Validate email format
    df = df[df['email'].str.contains(
        r'^[\w\.-]+@[\w\.-]+\.\w+$', regex=True
    )]

    # Standardise city formatting
    df['city'] = df['city'].str.strip().str.title()

    print(df.head())
    return df

def load(df,output_file):

    df = df.to_csv(output_file, index = False)

    return df

def main():
    input_file = r"C:\Users\Sinethemba Khoza\PycharmProjects\PythonProject\dirty_users_data.csv"
    output_file = r"C:\Users\Sinethemba Khoza\PycharmProjects\PythonProject\cleaned_users_data.csv"

    df = extract(input_file)
    df = transform(df)
    load(df,output_file)

if __name__ == "__main__":

    main()