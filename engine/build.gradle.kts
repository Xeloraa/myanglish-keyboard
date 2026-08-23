plugins {
    id("org.jetbrains.kotlin.jvm")
}

kotlin {
    jvmToolchain(17)
}

// Pure Kotlin engine module — no Android dependencies.
// Phase 3: data-driven mappings, bounded segmentation, curated vocabulary.

dependencies {
    // Official Kotlin test API (same Kotlin version as the project). Test-only.
    testImplementation(kotlin("test"))
}

tasks.test {
    useJUnitPlatform()
}
