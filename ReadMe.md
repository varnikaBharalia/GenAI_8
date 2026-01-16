# Text Splitting 
1) is the process of breaking large chunks of text (like articles, PDFs, HTML pages, or
books) into smaller, manageable pieces (chunks) that an LLM can handle effectively

2) LLM have a limit on the input . 

            a) Overcoming model limitations: Many embedding models and language models have maximum input size constraints. Splitting allows us to process documents that would otherwise exceed these limits.

            b) Downstream tasks - Text Splitting improves nearly every LLM powered task .
            1. embedding - more accurate vectors.
            2. semantic search - searching more focused, not noise
            3. summmarisation - prevents hallicunation and topic drift.

            c) Optimizing computational resources: Working with smaller chunks of text can be
more memory-efficient and allow for better parallelization of processing tasks.

------------------------------------------------
Types of Text Splitters 
        1) Length Based splitiing 