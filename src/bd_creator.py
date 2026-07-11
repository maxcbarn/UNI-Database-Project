import argparse
import os
import subprocess

DB_NAME = "pbd"
DB_USER = "postgres"
DB_HOST = "localhost"
DB_PASSWORD = "123"

env = os.environ.copy()
env["PGPASSWORD"] = DB_PASSWORD


def run(cmd):
    subprocess.run(cmd, env=env, check=True)


parser = argparse.ArgumentParser()
parser.add_argument(
    "--delete",
    action="store_true",
)
parser.add_argument(
    "--create",
    action="store_true",
)

parser.add_argument(
    "--inputdata",
    action="store_true",
)

args = parser.parse_args()

# Ensure PostgreSQL is running
subprocess.run(
    ["sudo", "systemctl", "enable", "--now", "postgresql"],
    check=True,
)

if args.delete:
    run([
        "psql",
        "-h", DB_HOST,
        "-U", DB_USER,
        "-d", "postgres",
        "-c", f"DROP DATABASE IF EXISTS {DB_NAME} WITH (FORCE);",
    ])
    
if args.create:
    # create db schema

    run([
        "psql",
        "-h", DB_HOST,
        "-U", DB_USER,
        "-c", f"CREATE DATABASE Pbd;",
    ])

    run([
        "psql",
        "-h", DB_HOST,
        "-U", DB_USER,
        "-d", DB_NAME,
        "-f", "src/db/SetupSchema.sql",
    ])

    # creating tables

    run([
        "psql",
        "-h", DB_HOST,
        "-U", DB_USER,
        "-d", DB_NAME,
        "-f", "src/db/tables/Category.sql",
    ])


    run([
        "psql",
        "-h", DB_HOST,
        "-U", DB_USER,
        "-d", DB_NAME,
        "-f", "src/db/tables/Items.sql",
    ])
    
    run([
        "psql",
        "-h", DB_HOST,
        "-U", DB_USER,
        "-d", DB_NAME,
        "-f", "src/db/tables/Audition.sql",
    ])

    run([
        "psql",
        "-h", DB_HOST,
        "-U", DB_USER,
        "-d", DB_NAME,
        "-f", "src/db/tables/AuditedItems.sql",
    ])

    run([
        "psql",
        "-h", DB_HOST,
        "-U", DB_USER,
        "-d", DB_NAME,
        "-f", "src/db/tables/ItemsToAudited.sql",
    ])

    run([
        "psql",
        "-h", DB_HOST,
        "-U", DB_USER,
        "-d", DB_NAME,
        "-f", "src/db/tables/Building.sql",
    ])

    run([
        "psql",
        "-h", DB_HOST,
        "-U", DB_USER,
        "-d", DB_NAME,
        "-f", "src/db/tables/Room.sql",
    ])

    run([
        "psql",
        "-h", DB_HOST,
        "-U", DB_USER,
        "-d", DB_NAME,
        "-f", "src/db/tables/FixedBuildingItem.sql",
    ])

    run([
        "psql",
        "-h", DB_HOST,
        "-U", DB_USER,
        "-d", DB_NAME,
        "-f", "src/db/tables/FixedRoomItem.sql",
    ])
    
    run([
        "psql",
        "-h", DB_HOST,
        "-U", DB_USER,
        "-d", DB_NAME,
        "-f", "src/db/tables/LostItems.sql",
    ])
    run([
        "psql",
        "-h", DB_HOST,
        "-U", DB_USER,
        "-d", DB_NAME,
        "-f", "src/db/tables/Ocurrences.sql",
    ])

    # creating triggers

    run([
        "psql",
        "-h", DB_HOST,
        "-U", DB_USER,
        "-d", DB_NAME,
        "-f", "src/db/triggers/OcurrencesTriggers.sql",
    ])


    # creating functions

    run([
        "psql",
        "-h", DB_HOST,
        "-U", DB_USER,
        "-d", DB_NAME,
        "-f", "src/db/procedures/ItemsProcedures.sql",
    ])



    run([
        "psql",
        "-h", DB_HOST,
        "-U", DB_USER,
        "-d", DB_NAME,
        "-f", "src/db/procedures/OcurrencesProcedures.sql",
    ])


    run([
        "psql",
        "-h", DB_HOST,
        "-U", DB_USER,
        "-d", DB_NAME,
        "-f", "src/db/procedures/AuditionProcedures.sql",
    ])

    # views

    run([
        "psql",
        "-h", DB_HOST,
        "-U", DB_USER,
        "-d", DB_NAME,
        "-f", "src/db/views/Views.sql",
    ])


    # creating users
    
    run([
        "psql",
        "-h", DB_HOST,
        "-U", DB_USER,
        "-d", DB_NAME,
        "-f", "src/db/users/Employee.sql",
    ])
    
    run([
        "psql",
        "-h", DB_HOST,
        "-U", DB_USER,
        "-d", DB_NAME,
        "-f", "src/db/users/Auditor.sql",
    ])




if args.inputdata:
    run([
        "psql",
        "-h", DB_HOST,
        "-U", DB_USER,
        "-d", DB_NAME,
        "-f", "src/db/InputData.sql",
    ])