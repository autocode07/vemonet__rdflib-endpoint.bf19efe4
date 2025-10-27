import time
from typing import Any, Callable, Dict, Optional, Union

from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from rdflib import ConjunctiveGraph, Dataset, Graph
from rdflib.query import Processor

from rdflib_endpoint.sparql_router import EXAMPLE_SPARQL, SparqlRouter

__all__ = [
    "SparqlEndpoint",
]


class SparqlEndpoint(FastAPI):
    """
    Class to deploy a SPARQL endpoint using a RDFLib Graph.
    """

    def __init__(self, *args: Any, path: str='/', title: str=
        'SPARQL endpoint for RDFLib graph', description: str=
        """A SPARQL endpoint to serve machine learning models, or any other logic implemented in Python. 
[Source code](https://github.com/vemonet/rdflib-endpoint)"""
        , version: str='0.1.0', graph: Union[None, Graph, ConjunctiveGraph,
        Dataset]=None, functions: Optional[Dict[str, Callable[..., Any]]]=
        None, processor: Union[str, Processor]='sparql', custom_eval:
        Optional[Callable[..., Any]]=None, enable_update: bool=False,
        cors_enabled: bool=True, public_url: str=
        'https://your-endpoint/sparql', example_query: str=EXAMPLE_SPARQL,
        example_queries: Optional[Dict[str, Dict[str, str]]]=None, favicon:
        str='https://rdflib.readthedocs.io/en/stable/_static/RDFlib.png',
        **kwargs: Any) ->None:
        """
        Constructor of the SPARQL endpoint, everything happens here.
        FastAPI calls are defined in this constructor
        """
        # Initialize FastAPI parent class
        super().__init__(
            *args,
            title=title,
            description=description,
            version=version,
            **kwargs
        )
        
        # Store configuration
        self.graph = graph
        self.functions = functions
        self.processor = processor
        self.custom_eval = custom_eval
        self.enable_update = enable_update
        self.public_url = public_url
        self.example_query = example_query
        self.example_queries = example_queries
        self.favicon = favicon
        
        # Add CORS middleware if enabled
        if cors_enabled:
            self.add_middleware(
                CORSMiddleware,
                allow_origins=["*"],
                allow_credentials=True,
                allow_methods=["*"],
                allow_headers=["*"],
            )
        
        # Create and include the SPARQL router
        sparql_router = SparqlRouter(
            graph=graph,
            functions=functions,
            processor=processor,
            custom_eval=custom_eval,
            enable_update=enable_update,
            public_url=public_url,
            example_query=example_query,
            example_queries=example_queries,
            favicon=favicon
        )
        
        # Include the router at the specified path
        self.include_router(sparql_router, prefix=path.rstrip('/'))
