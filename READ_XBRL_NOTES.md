# Documentation for arelle and xule

## Pre-load cache (run only once while online)

when you first build your cache, you should set the `internetConnectivity` to `online` to arelle can download the necesssary taxonomies and store them locally.  The `xdgConfigHome` ensure the cache is saved to your specified location.

If your XBRL string reference external schema or linkbase, arelle will attempt to discover and load them based on the `schemaLocation` or `link:linkbaseRef` declaration within the string.  Ensure these referened files are accessible to arelle (either locally or via a network).

Usage:
```python
cntlr_online.webCache.clear()  #optional: start with a fresh cache
cntlr_online.discover(entry_point_file)
cntlr_online.close()
print(f'cache files should now be stored in: {os.path.join(local_cache_path, "cache")}')
print("-- PRE-LOADING COMPLETE --")
#arelle will look for the required files exclusively in the local cache.
offline_options = RuntimeOptions()
offline_options.xdgConfigHome = local_cache_path
offline_options.internetConnectivity = 'offline'
#controller
cntlr_online = Cntlr.Cntlr(runtimeOptions=offline_options)
cntlr_online.discover(entry_point_file)
#arelle will now perform discovery using only the local cache.
#if a file is not in the cache, it will fail.
cntlr_online.close()
```


## Primary Classes and Workflow

In arelle, you do not directly instantiate the ModelDocument class.  Instead, it is managed internally by the ModelXbrl objects, which represents a complete XBRL document set (DTS).  You load an XBRL file using modelManager.load(), which returns a ModelXbrl instance, and then access the individual ModelDocument objects from there.

When arelle performs 'discovery,' it doesn't just load the single entry point file.  It also follows all the links and references within that file to build a complete DTS.  This includes:

* SchemaRef elements to load the XBRL schema.
* LinkbaseRef elements to load definitions, presentations, calculation, and label linkbases.
* Import statements in the schemas to find the load dependent schemas.

The session.get_model() method then gives you access to teh fully discovered and loaded DTS, represented by the ModelXbrl objects.




### Basic classes

This object-oriented structure separates concerns: the Cntlr handles control flow, the ModelManager manages loaded models, the ModelXbrl holds the XBRL-specific data and DTS, and the ModelObject family provides granular access to the XML and XBRL elements. 

Arelle uses several core classes to manage the lifecycle and content of an XBRL document. The primary classes model the overall XBRL document set, individual documents, and the XBRL concepts and relationships contained within. [1, 2, 3, 4]  
Core classes and their relationships 
 (Controller) 
• Purpose: The central application controller that coordinates all Arelle activities. It provides the user interface (command-line, GUI, web server) and manages the overall application state. 
• Relationship: The  creates and holds a reference to a  object. [5]  
• Purpose: A singleton class that acts as the high-level manager for all XBRL models within an Arelle session. It provides the interface between the  and the XBRL processing. 
• Relationship: The  is responsible for loading XBRL documents and creating the corresponding  objects. It is the factory for  instances. [2, 5, 6, 7, 8]  

• Purpose: Represents an entire XBRL document set (a DTS). This includes the XBRL instance document, the DTS (taxonomy), test cases, or versioning reports. 
• Relationship: 

	• It is created by the . 
	• It contains a collection of  objects, which represent the individual XML files within the DTS. 
	• It provides methods for accessing the XBRL concepts, facts, relationships, and validations. [2, 3, 8, 9, 10]  

• Purpose: Represents a single XML document within an XBRL DTS, such as a schema, linkbase, or instance file. 
• Relationship: 

	• A  object contains one or more  objects. 
	• It is created during the DTS discovery process initiated by the . [2, 3, 11]  

 and its subclasses • Purpose: A base class for representing an XML element within a loaded XBRL document. Instead of relying on a traditional XML processor's opaque schema model, Arelle uses these custom proxy objects to gain access to PSVI-validated element and attribute content and other XBRL-specific features. 
• Relationship: 

	• The  is composed of  instances. 
	• : A subclass of  specifically for XBRL concepts defined in the taxonomy. 
	• : A subclass representing a single XBRL fact (item or tuple) from an instance document. 
	• : Represents a specific relationship (arc) between two XBRL concepts. These are not part of the XML element tree directly but are referenced by . [4, 12, 13, 14, 15]  

• Purpose: A class for representing and managing collections of relationships (arcs) in a linkbase. It allows for efficient traversal of XBRL relationships, such as presentation, calculation, and definition relationships. 
• Relationship: 

	• The  object has methods to retrieve  instances based on specified arcroles and link roles. 
	• A  contains  objects. [10, 16, 17]  

How they work together 

1. Initialization: A  instance is created, which in turn initializes the . 
2. Loading: When a user loads an XBRL document (like a filing or taxonomy), the  directs the  to load it. The  creates a  object to represent the entire DTS. 
3. Discovery: The  object loads the entry-point document (e.g., the instance file) and performs DTS discovery to find all associated schemas and linkbases. As it discovers each new XML document, it creates a  object for it. 
4. Parsing and Modeling: As the individual documents are parsed, Arelle's custom XML parser creates specialized  subclasses (, , etc.) for each relevant XML element. These objects hold the data and behavior related to that part of the XBRL. 
5. Relationships: When needed, the  can generate a  to handle a specific type of relationship, like a presentation tree. This set dynamically builds the relationships between the  and other objects. 
6. Validation and Access: Once loaded, the  provides a complete model of the XBRL data, allowing for validation, data extraction, and other processing. [2, 3, 4, 5, 6, 9, 10, 11, 13, 16]  

I've provided an overview of the core classes in Arelle. Would you like me to put together some example code showing how these classes are used to load a document and access some data? [1]  

AI responses may include mistakes.

[1] https://arelle.readthedocs.io/en/2.37.32/python_api/python_api.html
[2] https://arelle.readthedocs.io/en/2.14.1/apidocs/arelle/arelle.ModelXbrl.html
[3] https://arelle.readthedocs.io/en/2.17.3/apidocs/arelle/arelle.ModelXbrl.html
[4] https://arelle.readthedocs.io/en/2.27.4/apidocs/arelle/arelle.ModelInstanceObject.html
[5] https://arelle.readthedocs.io/en/2.18.0/apidocs/arelle/arelle.Cntlr.html
[6] https://arelle.readthedocs.io/en/2.36.2/apidocs/arelle/arelle.ModelManager.html
[7] https://arelle.readthedocs.io/en/2.30.9/apidocs/arelle/arelle.ModelManager.html
[8] https://arelle.readthedocs.io/en/2.14.1/apidocs/arelle/arelle.ModelXbrl.html
[9] https://arelle.readthedocs.io/en/2.36.0/apidocs/arelle/arelle.ModelXbrl.html
[10] https://arelle.readthedocs.io/en/2.14.1/apidocs/arelle/arelle.ModelXbrl.html
[11] https://arelle.readthedocs.io/en/2.21.3/apidocs/arelle/arelle.ModelDocument.html
[12] https://arelle.readthedocs.io/en/2.20.1/apidocs/arelle/arelle.ModelObject.html
[13] https://arelle.readthedocs.io/en/2.20.1/apidocs/arelle/arelle.ModelObject.html
[14] https://arelle.readthedocs.io/en/2.25.1/apidocs/arelle/arelle.ModelDtsObject.html
[15] https://arelle.readthedocs.io/en/2.31.3/apidocs/arelle/arelle.ModelDtsObject.html
[16] https://arelle.readthedocs.io/en/2.33.0/apidocs/arelle/arelle.ModelDtsObject.html
[17] https://arelle.readthedocs.io/en/2.16.0/apidocs/arelle/arelle.ModelRelationshipSet.html




## Document Types

In the Arelle python library, the numbers for the ModelDocument.Type correspond to specific types of XBRL documents or related file types. These integer values are defined in an enumerated type, or enum, within the arelle.ModelDocument class. 

The most common types include:

2: SCHEMA: An XBRL Taxonomy Schema file (.xsd).
3: LINKBASE: An XBRL Linkbase file, such as for labels or presentation relations.
4: INSTANCE: An XBRL Instance document (.xbrl).
5: INLINEXBRL: An Inline XBRL document (.xhtml). 

The full list of type numbers and their meanings is shown below: 

Number 	        Document Type	            Description
0	        UnknownXML	            An XML file that Arelle does not recognize as any of the other types.
1	        UnknownNonXML	        A non-XML file.
2	        SCHEMA	                An XML Schema (XSD) document, part of a DTS.
3	        LINKBASE	            An XBRL linkbase document.
4	        INSTANCE	            A standard XBRL instance document.
5	        INLINEXBRL	            An Inline XBRL (iXBRL) document.
6	        DTSENTRIES	            A special type of entry point document for a Disclosure System's DTS.
7	        INLINEXBRLDOCUMENTSET	A document set for processing a collection of Inline XBRL files.
8	        VERSIONINGREPORT	    An XBRL versioning report document.
9	        TESTCASESINDEX	        An index file that points to a series of test cases.
10	        TESTCASE	            A test case document used to test conformance with specifications.
11	        REGISTRY	            A registry file.
12	        REGISTRYTESTCASE	    A test case for a registry.
13	        XPATHTESTSUITE	        A test suite for XPath expressions.
14	        RSSFEED	                An RSS feed, which is one of the specialized XML structures Arelle can handle.
15	        ARCSINFOSET	            A document representing an arc infoset.
16	        FACTDIMSINFOSET	        A document representing a fact dimensions infoset.
17	        HTML	                An HTML document.