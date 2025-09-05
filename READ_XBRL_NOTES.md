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