# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "44a721bc-6958-4e44-9796-4d645fa6b499",
# META       "default_lakehouse_name": "deployment_logs",
# META       "default_lakehouse_workspace_id": "00000000-0000-0000-0000-000000000000",
# META       "known_lakehouses": [
# META         {
# META           "id": "44a721bc-6958-4e44-9796-4d645fa6b499",
# META           "workspace_id": "00000000-0000-0000-0000-000000000000"
# META         }
# META       ]
# META     },
# META     "environment": {
# META       "environmentId": "5c2cc5de-72af-468a-8512-b249d9872bd7",
# META       "workspaceId": "1ef248d1-1200-4b6c-9c51-83440753ea78"
# META     }
# META   }
# META }

# CELL ********************

from fabric_devops import AppLogger, FabricRestApi, PowerBiRestApi

AppLogger.log_step('Running deployment job to connect semantic model to warehouse')

model = FabricRestApi.get_item_by_name('Product Sales Model', 'SemanticModel')
warehouse = FabricRestApi.get_item_by_name('sales', 'Warehouse')

FabricRestApi.update_model_with_warehouse_sql_datasource(model, warehouse)

sql_datasource = PowerBiRestApi.get_sql_dataource_from_semantic_model(model['id'])

connection = FabricRestApi.create_sql_connection_with_workspace_identity(
    sql_datasource['server'],
    sql_datasource['database'],
    warehouse)

AppLogger.log_substep('Binding semantic model to ADLS connection')
PowerBiRestApi.bind_semantic_model_to_connection(model['id'], connection['id'])

AppLogger.log_substep('Refreshing imported data for semantic model')
PowerBiRestApi.refresh_semantic_model(model['id'])


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
