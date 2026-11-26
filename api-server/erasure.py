from reedsolo import RSCodec

def split_file(data, num_chunks):

    chunk_size = len(data) // num_chunks

    chunks = []

    rsc = RSCodec(10)

    for i in range(num_chunks):

        start = i * chunk_size

        if i == num_chunks - 1:
            end = len(data)
        else:
            end = (i + 1) * chunk_size

        chunk = data[start:end]

        encoded = rsc.encode(chunk)

        chunks.append(encoded)

    return chunks