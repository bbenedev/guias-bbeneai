#!/bin/bash
# Le da una tarea al trabajador y espera a que termine
aoe -p demo send worker "$1"
aoe -p demo session wait worker --until running --timeout 20000
aoe -p demo session wait worker --until idle --until waiting --timeout 240000
