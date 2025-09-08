Arelle's core architecture uses a set of interrelated classes to manage the XBRL
lifecycle, from loading and parsing documents to validation and presentation. The
core classes can be organized into three main layers: the controller,the modelmanager and the XBRL model.

## Core class layers and their purpose

1. Controller (`Cntlr`)
The `Cntlr` and its subclasses form the topmost layer,managing the user interface and overall application workflow. It is the primary point of contact for users interacting with Arelle.

__Purpose:__ The controller is responsible for handling user input (from the command line, GUI,
or a web service), loading XBRL objects, initiating validation, and displaying results.

__Key classes:__
`Cntlr`: The base controller class.
`CntlrCmdLine`: Handles command-line operations, parsing arguments and running tasks.
`CntlrWinMain`: Manages the desktop GUI, using tkinter for platform compatibility.
`CntlrWebMain`: Facilitates the web service interface for integrating Arelle with other
applications.

2. Model manager (`ModelManager`)
The `ModelManager` acts as the central interface between the controller and the XBRL
model. It handles the creation and destruction of XBRL objects and manages the application's global state.

__Purpose:__ It is the "session" manager for an XBRL processing task, loading XBRL-related files (such as instances or taxonomies) at the controller's request and providing the controller with a reference to the resulting ModelXbrl object.

__Key features:__ `ModelManager` is a singleton, meaning only one instance can run per process. This is important for preventing thread-safety issues due to Arelle's use of shared global state.

3. XBRL model (`ModelXbrl`)
The `ModelXbrl` class and its components represent the loaded XBRL data, including instances, taxonomies (DTSes), and other related documents. It is the single, integrated object model that holds all the semantic information from the XBRL documents.

__Purpose:__ It provides a structured, programmatically accessible representation of the entire
XBRL document set. It contains collections of facts, relationships, concepts, and other
XBRL-specific metadata.

__Key classes and relationships:__
`ModelXbrl:` This is the primary class that aggregates all the information from a loaded
XBRL filing. It contains methods for navigating the document, retrieving facts, and accessing relationships.
`ModelDocument`: Represents an individual XBRL file within the DTS (e.g., an instance document, schema, or linkbase). The ModelXbrl object loads and manages multiple ModelDocument objects.
`ModelObject`: A base class that represents an element from an XBRL document, often acting as a proxy for the underlying XML (lxml) element. Subclasses include:
`ModelConcept`: Represents a concept from the XBRL taxonomy.
`ModelFact`: Represents a fact from the XBRL instance document.
`ModelRelationship`: Represents a relationship defined in a linkbase, such as a presentation, calculation, or definition relationship.
`ModelRelationshipSet`: Manages sets of relationships by type (arcrole). The ModelXbrl object generates and caches these sets on demand to efficiently provide topology views for a given arcrole.


## Class Relationships

```mermaid
graph TD
    subgraph "Application Layer"
        Cntlr[Cntlr (Base Class)] --> CntlrCmdLine[CntlrCmdLine]
        Cntlr --> CntlrWinMain[CntlrWinMain (GUI)]
        Cntlr --> CntlrWebMain[CntlrWebMain (Web Service)]
    end
    subgraph "Model Management Layer"
        ModelManager[ModelManager (Singleton)]
    end
    subgraph "Data Model Layer"
        ModelXbrl[ModelXbrl]
        ModelObject[ModelObject (Base Class)]
        ModelDocument[ModelDocument]
        ModelRelationshipSet[ModelRelationshipSet]
        ModelConcept[ModelConcept]
        ModelFact[ModelFact]
        ModelRelationship[ModelRelationship]
    end

Cntlr -- "loads XBRL documents" --> ModelManager
ModelManager -- "provides reference to" --> ModelXbrl
ModelXbrl -- "loads and manages" --> ModelDocument
ModelXbrl -- "contains a collection of" --> ModelObject
ModelXbrl -- "generates and caches" --> ModelRelationshipSet
ModelDocument -- "contains elements that are wrapped by" --> ModelObject
ModelObject -- "specialized via inheritance" --> ModelConcept
ModelObject -- "specialized via inheritance" --> ModelFact
ModelObject -- "specialized via inheritance" --> ModelRelationship
ModelRelationshipSet -- "is composed of" --> ModelRelationship
```


## Interaction Flow
1. A user interacts with a `Cntlr` subclass (e.g., `CntlrCmdLine` ), providing a command to load a file.
2. The `Cntlr` requests the `ModelManager` to load the speci$ed XBRL document.
3. The `ModelManager` orchestrates the creation of a new `ModelXbrl` instance, which begins the process of parsing the entry point $le.
4. The `ModelXbrl` object loads the initial `ModelDocument` and recursively discovers and loads all other documents referenced in the DTS.
5. As the XML is parsed, elements are wrapped in Arelle's model objects ( `ModelConcept`, `ModelFact` , `ModelRelationship`, etc.).
6. The `ModelXbrl` and its constituent model objects are then used by the controller for further operations, such as validation or generating a view.
7. The controller can request a specific `ModelRelationshipSet` from `ModelXbrl` to navigate
the relationships between concepts, dimensions, or other XBRL elements.