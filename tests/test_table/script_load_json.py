import sys
from arelle import Cntlr
from arelle.api.Session import Session
from arelle.RuntimeOptions import RuntimeOptions

import json



def load_json_instance(file_path):
    """
    Loads an XBRL-JSON instance file programmatically using Arelle.
    
    Args:
        file_path (str): The path to the XBRL-JSON file.
    """
    # Create an Arelle controller instance
    controller = Cntlr.Cntlr("my_instance_loader")
    #session = Session()

    try:
        options = RuntimeOptions(
            entrypointFile=json_file_path,
            plugins='loadFromOIM',
            pluginOptions={
                'excludeDesignatedEnumerations':'',
                'annotateEnumerationsDocumentation':'',
                'annotateElementDocumentation':'',
                'saveLang':''
            }
        )
        #model_xbrl = controller.modelManager.modelXbrl.create(json_file_path, isOim=True)
        #model_xbrl = session.create(json_file_path, isOim=True)
        print(dir(controller))
        #controller.pluginLoader.enablePlugin("loadFromOIM")
        model_xbrl = controller.modelManager.load(json_file_path, isOim=True)
        #taxonomy_dts.createInstance(url=str(json_file_path))
        print('yay!')
        print(model_xbrl)
        print(model_xbrl.facts)


        #model_xbrl = session.run(options)

        # Define the plugin to be used to load the OIM-compliant JSON file.
        #controller.webCache.parameters['plugins'] = "loadFromOIM"
        # Open the XBRL-JSON instance using the controller's model manager
        # The file is passed as a string, but the plugin handles the loading.
        #model_xbrl = controller.modelManager.load(file_path)
        if model_xbrl:
            print(f"Successfully loaded file: {model_xbrl.fileSource.url}")
            print(f"Document type: {model_xbrl.modelDocument.type}")
            # You can now perform other actions, like validation or data extraction
            # For example, to perform validation and print log messages:
            controller.modelManager.validate()    
            # Retrieve the validation log messages
            '''
            log_messages = controller.logHandler.get => {
            print("\nValidation Log:")
            for log_entry in log_messages:
                print(f"[{log_entry.level}] {log_entry.messageCode}: {log_entry.message}")
            '''
            # Access facts from the loaded model
            # Note that the data model is based on xBRL-XML after conversion.
            facts = model_xbrl.facts
            print(f"\nNumber of facts found: {len(facts)}")
            if facts:
                print("\nFirst 5 facts:")
                for fact in list(facts)[:5]:
                    print(f"Concept: {fact.qname}, Value: {fact.value}")
        else:
            print(f"Failed to load the file: {file_path}")
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        # Always close the controller instance when done
        controller.close()



if __name__ == "__main__":
    # Specify the path to your XBRL-JSON instance file
    json_file_path = "./data/example2.json"

    json_data = {
        "facts": [
            {
                "aspects": {
                    "concept": "us-gaap:Revenues",
                    "period": { "instant": "2024-12-31" },
                    "dimensions": {
                        "ex:EntityNameAxis": "ACME Inc."
                    }
                },
                "unit": "usd",
                "value": "1234567"
            }
        ],
        "uri": "http://example.com/some_instance",
        "dts": [
            "https://www.xbrl.org/taxonomy/us-gaap-2024-12-31.xsd"
        ],
        "namespaces": {
            "us-gaap": "http://fasb.org/us-gaap/2024-12-31",
            "ex": "http://example.com/2024-12-31"
        }
    }

    json_file_path = "example_oim.json"
    with open(json_file_path, "w") as f:
        json.dump(json_data, f, indent=4)


    # Run the function to load the file
    load_json_instance(json_file_path)