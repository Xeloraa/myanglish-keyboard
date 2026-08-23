pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}

dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}

rootProject.name = "MyanglishKeyboard"

include(":engine")
include(":android")
include(":research-adapter")
project(":research-adapter").projectDir = file("research/engine-adapter")
