# Section A: Limitations of RDBMS (Relational Databases)
Relational Databases such as MySQL are built on fixed schemas, where each table must follow a predefined structure. This becomes a limitation when FlexiMart expands into higly diverse product Categories. For example, Laptops may require attributes like RAM, processor, and stroage, while shoes need size,  color, and material. In a relational design, this would require either adding many nullable columns or creating multiple specialized Tables, both of which increase complexity and reduce Maintainability. Frequent schema changes areanother challenge. Each time a new product type is introduced, the database schema must be altered, which can lead to downtime,migration overhead, and risk of data inconsistency.

# Section B: Benefits of Using MongoDB (NoSQL)
MongoDB a leading NoSQL database, offers significant benefits including 

#Schema Flexibility
stores data in JSON-like documents Ideal for rapidly evolving applicatons.

#High Performance  
Fast read and write operations.Supports indexing and in-memory processing

#Horizontal Scalability 
Built-in sharding data across multiple servers.                         Easily scales as users and data grow.

#High Availability 
Improves reliability for critical application    

# Section C: Trade-offs of Using MongoDB
Despite its flexibility, MongoDB has some disadvantages compared to MySQL. First, it provides weaker support for complex transactions across multiple documents.while MongoDB now supports multi-document transaction, they are generally more resource-intensive than in relational databases, making MySQL a better choice for highly transactional systems such financial accounting. And Second, the lack of enforced schema can lead to inconsistent data if proper validation is not implemented at the application level.