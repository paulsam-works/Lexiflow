
import glob
import json
import os
from pathlib import Path
from typing import Literal

import pandas as pd
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.utils.dataframe import dataframe_to_rows
from pydantic import BaseModel, Field
from utility.lineageUtil import _build_lineage
from utility.glossaryUtil import _build_glossary

load_dotenv()





if __name__ == "__main__":
    output_path = "output/lineagae_redshift_etl7.json"
    output_glossary_path = "output/glossary_redshift_etl7.json"
    input_path = "data/etl5/*.sql"
    config_ext = ".yaml"
    print(" starting the lineage analysis")
    rsql_files, config_files, lineage_data =_build_lineage(input_glob=input_path,config_ext=config_ext,output_path=output_path)
    #rsql_files, config_files= load_rsql_etl_scripts(input_glob=input_path, config_ext=config_ext)
    glossary_data =_build_glossary(input_glob=input_path,config_ext=config_ext,output_path=output_glossary_path)
    print("==============================================")
    #print(rsql_files)
    print("==============================================")
    #print(config_files)
    print("==============================================")
