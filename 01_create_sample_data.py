"""
01_create_sample_data.py

WHAT THIS SCRIPT DOES:
- Generates sample documents about technology topics
- Creates realistic content for knowledge graph extraction
- Stores documents in data/sample_documents.json
- Provides diverse examples for entity and relationship extraction

OUTPUT:
- data/sample_documents.json: JSON file with document list
  Each document contains: id, title, content, category, keywords

USAGE:
    python 01_create_sample_data.py
"""

import json
import os
from datetime import datetime
from pathlib import Path
from config import DATA_DIR


def create_sample_documents():
    """
    Generate sample documents for knowledge graph construction.
    
    Returns:
        list: List of document dictionaries with metadata
    """
    
    documents = [
        {
            "id": "doc_001",
            "title": "The Rise of Artificial Intelligence at Tech Companies",
            "category": "AI & Technology",
            "keywords": ["AI", "Machine Learning", "Neural Networks"],
            "content": """
            Artificial Intelligence has revolutionized how technology companies operate.
            OpenAI, founded by Sam Altman and others, created GPT-4, a breakthrough language model.
            Google DeepMind, led by Demis Hassabis, develops advanced AI systems.
            These companies work with cutting-edge neural networks and machine learning algorithms.
            The field continues to evolve with innovations in deep learning and transformers.
            """
        },
        {
            "id": "doc_002",
            "title": "Cloud Computing: Infrastructure for the Modern Web",
            "category": "Cloud Technology",
            "keywords": ["Cloud", "AWS", "Infrastructure"],
            "content": """
            Cloud computing has transformed IT infrastructure. Amazon Web Services (AWS),
            created by Jeff Bezos's Amazon, provides comprehensive cloud solutions.
            Microsoft Azure and Google Cloud compete in the cloud market.
            These platforms use distributed computing and virtualization technologies.
            Companies rely on cloud computing for scalability and reliability.
            """
        },
        {
            "id": "doc_003",
            "title": "Software Development Best Practices",
            "category": "Software Development",
            "keywords": ["DevOps", "Python", "Testing"],
            "content": """
            Modern software development emphasizes DevOps and continuous integration.
            Engineers use programming languages like Python, JavaScript, and Java.
            Automated testing and version control are essential practices.
            Git has become the standard for source code management.
            Teams follow Agile methodologies for efficient development cycles.
            """
        },
        {
            "id": "doc_004",
            "title": "Data Science and Analytics Revolution",
            "category": "Data Science",
            "keywords": ["Data", "Machine Learning", "Analytics"],
            "content": """
            Data science drives decision-making in enterprises. Organizations use analytics
            to extract insights from big data. Machine learning models predict customer behavior.
            Python libraries like Pandas, NumPy, and Scikit-Learn are essential tools.
            Data engineers build pipelines using technologies like Apache Spark and Hadoop.
            Statistical analysis and visualization inform business strategies.
            """
        },
        {
            "id": "doc_005",
            "title": "The Automotive Industry's Digital Transformation",
            "category": "Automotive & Tech",
            "keywords": ["Automotive", "Electric Vehicles", "AI"],
            "content": """
            Traditional automakers like Toyota and Ford embrace digital transformation.
            Tesla revolutionized the industry with electric vehicles and autonomous driving.
            Companies develop AI systems for vehicle safety and efficiency.
            The industry uses cloud computing for connected car services.
            Machine learning improves manufacturing processes and predictive maintenance.
            """
        },
        {
            "id": "doc_006",
            "title": "Cybersecurity in Enterprise Systems",
            "category": "Security",
            "keywords": ["Security", "Encryption", "Authentication"],
            "content": """
            Enterprise cybersecurity requires sophisticated defense mechanisms.
            Encryption protects sensitive data in transit and at rest.
            Multi-factor authentication enhances identity verification.
            Security teams monitor networks for anomalies using AI-powered systems.
            Blockchain technology provides immutable audit trails for critical systems.
            """
        },
        {
            "id": "doc_007",
            "title": "Mobile Application Development Trends",
            "category": "Mobile Development",
            "keywords": ["Mobile", "React", "iOS"],
            "content": """
            Mobile app development continues to evolve rapidly. React Native and Flutter
            enable cross-platform development. iOS and Android remain dominant platforms.
            Developers use machine learning for personalized user experiences.
            Cloud backends powered by serverless architecture scale applications efficiently.
            Push notifications and real-time updates engage users.
            """
        },
        {
            "id": "doc_008",
            "title": "Natural Language Processing Advances",
            "category": "AI & Technology",
            "keywords": ["NLP", "Language Model", "Transformers"],
            "content": """
            Natural Language Processing has reached new heights with transformer models.
            ChatGPT, created by OpenAI, demonstrates conversational AI capabilities.
            BERT and other pre-trained models solve various NLP tasks.
            Sentiment analysis, text classification, and translation drive applications.
            Multilingual models enable global accessibility of NLP technologies.
            """
        },
        {
            "id": "doc_009",
            "title": "Quantum Computing: The Next Frontier",
            "category": "Emerging Technology",
            "keywords": ["Quantum", "Quantum Computing", "Algorithms"],
            "content": """
            Quantum computing promises to solve complex problems exponentially faster.
            IBM, Google, and other tech giants invest heavily in quantum research.
            Quantum algorithms could revolutionize cryptography and optimization.
            Current quantum computers face challenges with error correction and scalability.
            Hybrid approaches combining classical and quantum computing show promise.
            """
        },
        {
            "id": "doc_010",
            "title": "DevOps and Infrastructure as Code",
            "category": "Software Development",
            "keywords": ["DevOps", "Kubernetes", "Docker"],
            "content": """
            DevOps practices streamline software delivery and infrastructure management.
            Docker containerization simplifies application deployment.
            Kubernetes orchestrates containers at scale across distributed systems.
            Infrastructure as Code tools like Terraform automate resource provisioning.
            CI/CD pipelines enable rapid and reliable software releases.
            """
        },
        {
            "id": "doc_011",
            "title": "Blockchain and Distributed Ledgers",
            "category": "Emerging Technology",
            "keywords": ["Blockchain", "Cryptocurrency", "Web3"],
            "content": """
            Blockchain technology enables decentralized systems and smart contracts.
            Bitcoin and Ethereum introduced cryptocurrency to mainstream adoption.
            Distributed ledgers provide transparency and security for transactions.
            Consensus mechanisms ensure data integrity across networks.
            Web3 applications explore new paradigms for data ownership and control.
            """
        },
        {
            "id": "doc_012",
            "title": "Edge Computing and IoT Integration",
            "category": "Computing Architecture",
            "keywords": ["Edge Computing", "IoT", "Real-time"],
            "content": """
            Edge computing processes data closer to its source for reduced latency.
            Internet of Things devices generate massive amounts of real-time data.
            Machine learning models run on edge devices for immediate decision-making.
            5G networks enable faster communication between devices and cloud systems.
            Smart cities leverage edge computing for efficient resource management.
            """
        }
    ]
    
    return documents


def save_documents(documents, output_path):
    """
    Save documents to JSON file.
    
    Args:
        documents (list): List of document dictionaries
        output_path (str): Path where to save the JSON file
    """
    # Create data directory if it doesn't exist
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    
    # Save to JSON
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(documents, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Successfully saved {len(documents)} documents to {output_path}")


def display_sample_documents(documents, num_samples=2):
    """
    Display sample documents for verification.
    
    Args:
        documents (list): List of document dictionaries
        num_samples (int): Number of documents to display
    """
    print(f"\n📄 Sample Documents (showing {num_samples} of {len(documents)}):\n")
    
    for i, doc in enumerate(documents[:num_samples], 1):
        print(f"Document {i}:")
        print(f"  ID: {doc['id']}")
        print(f"  Title: {doc['title']}")
        print(f"  Category: {doc['category']}")
        print(f"  Keywords: {', '.join(doc['keywords'])}")
        print(f"  Content Preview: {doc['content'][:100]}...")
        print()


def main():
    """
    Main function to generate and save sample data.
    """
    print("=" * 70)
    print("STEP 1: CREATE SAMPLE DATA")
    print("=" * 70)
    print("Creating sample documents for knowledge graph construction...\n")
    
    # Create documents
    documents = create_sample_documents()
    print(f"✅ Generated {len(documents)} sample documents")
    
    # Save to file
    output_path = SAMPLE_DATA_FILE
    save_documents(documents, output_path)
    
    # Display samples
    display_sample_documents(documents)
    
    # Print statistics
    print("\n📊 DATA STATISTICS:")
    print(f"  Total Documents: {len(documents)}")
    print(f"  Categories: {len(set(doc['category'] for doc in documents))}")
    print(f"  Total Keywords: {sum(len(doc['keywords']) for doc in documents)}")
    
    print("\n" + "=" * 70)
    print("✅ SAMPLE DATA CREATION COMPLETE")
    print("=" * 70)
    print(f"\nNext step: python 02_build_knowledge_graph_neo4j.py")
    print(f"This will build the knowledge graph in Neo4j from these documents.\n")


if __name__ == "__main__":
    main()
