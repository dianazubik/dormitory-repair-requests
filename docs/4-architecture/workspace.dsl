
workspace "Dormitory Repair Requests" "A system for managing repair requests in a student dormitory." {

    model {
        resident = person "Resident" "Submits repair requests and views their status."
        technician = person "Technician" "Views repair requests, assigns them and updates their status."

        dormitorySystem = softwareSystem "Dormitory Repair Requests" "A system for submitting, managing and tracking repair requests in a student dormitory." {
            webApp = container "Web App" "The interface residents and technicians use to manage repair requests." "HTML, JavaScript" "Browser"
            api = container "API" "Validates requests, applies business rules and manages repair request status." "Python"
            database = container "Database" "Stores residents, technicians, repair requests, categories and locations." "SQLite" "Database"
        }

        messengerBot = softwareSystem "Messenger Bot" "Sends notifications about new repair requests and status changes." "External"

        resident -> webApp "Submits repair requests and views their status"
        technician -> webApp "Views and manages repair requests"
        webApp -> api "Sends repair request operations" "JSON/HTTP"
        api -> database "Reads and writes repair request data" "SQL"
        api -> messengerBot "Sends repair request notifications" "HTTPS"
    }

    views {
        systemContext dormitorySystem "context" {
            include *
            autolayout tb
        }
        container dormitorySystem "containers" {
            include *
            autolayout tb
        }
        styles {
            element "Person" {
                shape Person
                background #08427b
                color #ffffff
            }
            element "Software System" {
                background #1168bd
                color #ffffff
            }
            element "External" {
                background #8a8a8a
                color #ffffff
            }
            element "Container" {
                background #438dd5
                color #ffffff
            }
            element "Database" {
                shape Cylinder
            }
            element "Browser" {
                shape WebBrowser
            }
        }
    }
}
