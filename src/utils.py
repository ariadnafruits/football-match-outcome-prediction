import os
import time
import matplotlib.pyplot as plt
import pickle

from ydata_profiling import ProfileReport  # generate quick data profiling reports
# (requires pkg_resources from setuptools in minimal environments)


# HELPING FUNCTIONS

def to_csv(df, name):
    """Export DataFrame to csv with timestamp."""
    ts = time.strftime("%Y%m%d-%H%M%S")
    output_path = os.path.join('..', 'results',  f'{ts}-{name}.csv')
    df.to_csv(output_path, index=False)
    print(f'Dataframe exported to {output_path}')

def to_excel(df, name):
    """Export DataFrame to Excel with timestamp."""
    ts = time.strftime("%Y%m%d-%H%M%S")
    output_path = os.path.join('..', 'results',  f'{ts}-{name}.xlsx')
    df.to_excel(output_path, index=False)
    print(f'Dataframe exported to {output_path}')      

def perform_eda(df):
    """Print basic exploratory data analysis."""    
    print(
        f'Shape:\n {df.shape}',
        f'Columns:\n {df.columns}',
        f'Types:\n {df.dtypes}',
        f'Head:\n {df.head()}',
        f'Tail:\n{df.tail()}',
        f"Describe:\n {df.describe(include='all')}",
        f'Unique values:\n{df.nunique()}',
        f'Null values:\n {df.isnull().sum()}',
        f'Duplicated:\n {df[df.duplicated()]}',
        sep='\n\n****************\n\n'
    )
    print('\n\n****************\n\n')
    print('Info:')
    df.info()   # prints directly to stdout

def generate_profiling_report(df, name):  
    """Generate and export a ydata-profiling HTML report."""    
    ts = time.strftime("%Y%m%d-%H%M%S")
    output_path = path = os.path.join("..", "results", f"{ts}-{name}-profiling.html")
    profile = ProfileReport(df, title=name)
    profile.to_file(output_path)  
    print(f"DataFrame profiling report exported to {output_path}")

def plot_pie_chart(values, labels, title, color_map):
    '''
    * values: array-like, values for each pie slice
    * labels: list-like, labels for each pie slice
    * title: str, title of the pie chart
    '''
    colors = [color_map.get(label, 'gray') for label in labels]
    plt.figure(figsize=(8, 6)) 
    plt.pie(x=values, labels=labels, autopct='%1.1f%%', colors=colors)
    plt.title(title)
    plt.show()      