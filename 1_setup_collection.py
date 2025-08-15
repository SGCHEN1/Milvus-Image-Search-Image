from pymilvus import MilvusClient

# Use the standalone Milvus on this Linux machine.
client = MilvusClient(uri="http://milvus-standalone:19530")

if client.has_collection(collection_name="image_embeddings"):
    client.drop_collection(collection_name="image_embeddings")

client.create_collection(
    collection_name="image_embeddings",
    vector_field_name="vector",
    dimension=512,
    auto_id=True,
    enable_dynamic_field=True,
    metric_type="COSINE",
)

print(client.get_load_state(collection_name="image_embeddings"))