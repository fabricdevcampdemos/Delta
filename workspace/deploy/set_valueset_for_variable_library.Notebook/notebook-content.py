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

# PARAMETERS CELL ********************

target_environment = None

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from fabric_devops import AppLogger, FabricRestApi, PowerBiRestApi

if target_environment in ['dev', 'test', 'prod']:
    variable_library = FabricRestApi.get_item_by_name('environment_settings', "VariableLibrary")
    FabricRestApi.set_active_valueset_for_variable_library(variable_library, target_environment)
else:
    AppLogger.log_step(f'Cannot set active value set to [{target_environment}]')

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

AppLogger.end_logging_session()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
