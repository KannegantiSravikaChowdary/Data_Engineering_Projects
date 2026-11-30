# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %sql
# MAGIC SELECT COUNT(*)
# MAGIC FROM manufacturing.manufacturing_schema.bronze_machines;
# MAGIC
# MAGIC
# MAGIC SELECT COUNT(*)
# MAGIC FROM manufacturing.manufacturing_schema.bronze_production;
# MAGIC
# MAGIC
# MAGIC SELECT COUNT(*)
# MAGIC FROM manufacturing.manufacturing_schema.bronze_quality_inspections;
# MAGIC
# MAGIC
# MAGIC SELECT COUNT(*)
# MAGIC FROM manufacturing.manufacturing_schema.bronze_machine_downtime;
# MAGIC