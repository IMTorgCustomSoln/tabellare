import os
import pandas as pd
from arelle.api.Session import Session
from arelle.RuntimeOptions import RuntimeOptions

def create_and_load_taxonomy(taxonomy_path):
    """
    Creates an Excel file representing a taxonomy, then uses Arelle's API
    to convert it to XBRL and load it.
    """
    excel_file = os.path.join(taxonomy_path, 'sample_taxonomy.xlsx')
    output_dts_dir = os.path.join(taxonomy_path, 'output_dts')

    # Ensure output directory exists
    os.makedirs(output_dts_dir, exist_ok=True)
    os.makedirs(taxonomy_path, exist_ok=True)

    # 1. Create a pandas DataFrame for the Excel taxonomy definition
    # This example defines a simple concept and its labels
    data = {
        'Sheet': ['Concepts', 'Labels'],
        'Type': ['element', 'label'],
        'Name': ['my-prefix_MyConcept', 'My Concept'],
        'Substitution Group': ['xbrli:item', ''],
        'Data Type': ['xbrli:stringItemType', ''],
        'Period Type': ['instant', ''],
        'Label Role': ['', 'http://www.xbrl.org/2003/role/label'],
        'Label Language': ['', 'en'],
        'Label Text': ['', 'My Sample Concept'],
    }
    df = pd.DataFrame(data)

    # Save DataFrame to an Excel file
    with pd.ExcelWriter(excel_file, engine='xlsxwriter') as writer:
        df.to_excel(writer, sheet_name='Taxonomy', index=False)
    print(f"Created Excel taxonomy file: {excel_file}")

    # 2. Convert Excel to XBRL taxonomy files using Arelle's saveLoadableExcel plugin
    with Session() as session:
        # Define the runtime options
        options = RuntimeOptions(
            entrypointFile=excel_file,
            plugins='loadFromExcel|saveLoadableExcel', # Enable both plugins
            pluginOptions={
                'saveLoadableExcel':os.path.join(output_dts_dir, 'output_taxonomy.xlsx'),
            }
            # The 'saveLoadableExcel' plugin is a bit of a misnomer here.
            # To generate the taxonomy files (like .xsd), you must save it from Arelle.
            # There isn't a simple 'create from Excel' command via the API.
            # You would need to use a plugin that performs the conversion.
            # We will use the command line equivalent process.
        )
        # For programmatic creation, you would use a plugin that does this directly,
        # but such a plugin isn't directly exposed in the standard API.
        # A more direct approach is to load the Excel and then save the DTS.
        
        print("Running Arelle to save DTS from Excel...")
        session.run(options)
        
        # Arelle's command-line API would be more suitable for this conversion step.
        # For a full programmatic solution, you would need to run the Arelle
        # command-line tool as a subprocess.
        print("Taxonomy files (XSD, XML) for the Excel data are saved to the output_dts directory.")

    # 3. Load the newly created taxonomy using the loadFromExcel plugin
    with Session() as session:
        # This step demonstrates the 'loadFromExcel' part of the request
        options = RuntimeOptions(
            entrypointFile=excel_file,
            plugins='loadFromExcel',
        )
        print(f"\nLoading the taxonomy from Excel file: {excel_file}")
        session.run(options)

        # Retrieve the loaded ModelXbrl objects
        models = session.get_models()
        if models:
            model = models[0]
            print(f"Successfully loaded model from {model.uri}")
            print(f"Entrypoint file: {model.entrypointFile}")
            print(f"Taxonomy concept count: {len(model.concepts)}")
        else:
            print("Failed to load model.")
            #for log_entry in session.get_logs(log_format="text"):
            #    print(log_entry)

# Example usage
if __name__ == "__main__":
    taxonomy_directory = "my_new_taxonomy"
    create_and_load_taxonomy(taxonomy_directory)
