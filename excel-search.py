import pandas as pd
import glob
import os
import timeit

alpthabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

urls = ["/home/lazy-dev/Documents/GitHub/upwork(portfolio)/Merger/Input/",
        "/home/lazy-dev/Documents/GitHub/Search-Engines-Tools/ecommerce_data/"]
#/home/lazy-dev/Documents/GitHub/upwork(portfolio)/Merger/Input/
#/home/lazy-dev/Documents/GitHub/Search-Engines-Tools/ecommerce_data/
#Search for term in every excel file in a folder.

def tokanize_query(query):
    
    query = query.lower()
    query = query.split()
    query = [q.strip() for q in query]
    print(query)
    return query



def search(path, query):
   
    files = glob.glob(f"{path}/*.xlsx")

    if not files:
        print("No excel files found in directory.")
        return
    
    results = {}

    for file in files:

        data = pd.read_excel(file)
        columns = data.columns
        file_name = file.split("/")[-1]
        results[file_name] = []
       
                  
        for column_letter, column in enumerate(columns):
            
            try:
                
                mask = data[column].str.contains(query, case=False, na=False)
                
                indexes = data[mask].index
                indexes = indexes.to_list()
                 
                if not indexes:
                    #print("pass")
                    continue

                for i in indexes:
                    
                    match_dict = {}
                        
                    match_row = data.loc[i]
                            
                    match_dict = match_row.to_dict()
                            
                    match_dict['row'] = i + 2
                    match_dict['column'] = alpthabet[column_letter]
                            
                    results[file_name].append(match_dict)

            except Exception as e:
                continue

    #print(results)
    return results
    


#while True:
    #print("Select folder: ")
    #path = input(">> ")
    #if not os.path.exists(path):
    #        print("No such directory.")
    #        continue
print("Search: ")
#query = input(">> ")
print("Serching, please wait...")
result = search(urls[0], "monitor 27in")

for key, value in result.items():
    for i in value:
        print("-"*60)
        print(f"Found at {key}.")
        print(f"Cell: {i["column"]}{i["row"]}")
print("-"*60)
 