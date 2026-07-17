# test_similarity.py

from services.emb_service import EmbeddingService
from services.sim_service import SimilarityService

embedding_service = EmbeddingService()
similarity_service = SimilarityService()

# Generate embedding for a query image
query_embedding = embedding_service.generate_embedding(
    "test_images/lion.jpg"
)

# Search similar images in the database
results = similarity_service.find_similar_images(
    query_embedding,
    limit=5
)

for result in results:
    print(result)