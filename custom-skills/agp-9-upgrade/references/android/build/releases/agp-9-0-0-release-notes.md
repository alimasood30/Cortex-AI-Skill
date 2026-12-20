# Android Gradle plugin 9.0 release notes

Android Gradle plugin (AGP) 9.0 is a major release with API and behavior
changes. To update to AGP 9.0.1, use the
[Android Gradle plugin Upgrade Assistant](https://developer.android.com/build/agp-upgrade-assistant):
it preserves existing behaviors where appropriate, so a project can move to
AGP 9.0 before adopting all the new defaults.

Two agent skills also help with the upgrade: for a non-KMP app, the
[AGP 9 upgrade skill](https://github.com/android/skills/tree/main/build-system/agp/agp-9-upgrade)
from the Android skills repository; for a KMP app, the
[AGP 9 upgrade skill](https://github.com/Kotlin/kotlin-agent-skills/tree/main/skills/kotlin-tooling-agp9-migration)
from JetBrains. See
[Extend Agent Mode with skills](https://developer.android.com/studio/gemini/skills)
for using skills in Android Studio.

## Compatibility

The maximum API level AGP 9.0 supports is API level 36.1.

|  | Minimum version | Default version | Notes |
|---:|:---:|:---:|---|
| Gradle | 9.1.0 | 9.1.0 | See [updating Gradle](https://developer.android.com/build/releases/gradle-plugin?buildsystem=ndk-build#updating-gradle). |
| SDK Build Tools | 36.0.0 | 36.0.0 | [Install](https://developer.android.com/studio/intro/update#sdk-manager) or [configure](https://developer.android.com/tools/releases/build-tools) SDK Build Tools. |
| NDK | N/A | 28.2.13676358 | [Install](https://developer.android.com/studio/projects/install-ndk#specific-version) or [configure](https://developer.android.com/studio/projects/install-ndk#apply-specific-version) a different NDK version. |
| JDK | 17 | 17 | See [setting the JDK version](https://developer.android.com/studio/intro/studio-config#jdk). |
| Kotlin Gradle plugin (KGP) | 2.2.10 | 2.2.10 | See [Runtime dependency on Kotlin Gradle plugin](#runtime-dependency-on-kotlin-gradle-plugin) below. |

## The `android` DSL now only implements the new public interfaces

AGP 7.x and 8.x still used the old DSL types (for example `BaseExtension`),
which also implemented the [new public interfaces](https://developer.android.com/reference/tools/gradle-api).
AGP 9.0 uses the new DSL interfaces exclusively, the implementations are new
fully hidden types, and access to the old, deprecated variant API is removed.

Updating to AGP 9.0 can require:

- **Built-in Kotlin compatibility:** the `org.jetbrains.kotlin.android`
  plugin is not compatible with the new DSL; migrate to built-in Kotlin (below).
- **KMP projects switch to the
  [Android Gradle Library Plugin for KMP](https://developer.android.com/kotlin/multiplatform/plugin):**
  `org.jetbrains.kotlin.multiplatform` in the same Gradle subproject as
  `com.android.library` or `com.android.application` is not compatible with
  the new DSL. The new KMP integration does not support KMP and the Android
  Application plugin in the same subproject; extract the Android app to a
  separate subproject.
- **Updated build files:** the DSL is meant to stay similar, but there are
  small changes (see [Changed DSL](#changed-dsl)).
- **Custom build logic on the new DSL and API:** replace internal DSL
  references with the public interfaces, usually one-to-one. Replace
  `applicationVariants` and similar APIs with the
  [`androidComponents` API](https://developer.android.com/build/extend-agp#variant-api-artifacts-tasks),
  which is designed to be more stable; this can be more complex. See the
  [Gradle Recipes](https://github.com/android/gradle-recipes/tree/agp-9.0)
  (`agp-9.0` branch) for examples.
- **Updated third-party plugins:** move to versions compatible with AGP 9.0;
  some plugins still depend on interfaces or APIs no longer exposed.

Deprecated `android`-block APIs the new DSL blocks, with replacements in the
detail file: `applicationVariants`, `libraryVariants`, `testVariants`, and
`unitTestVariants` (use `androidComponents.onVariants`); `variantFilter`
(use `androidComponents.beforeVariants`); `deviceProvider` and `testServer`
(use Gradle-managed devices); `sdkDirectory`, `ndkDirectory`,
`bootClasspath`, `adbExecutable`, and `adbExe` (use
`androidComponents.sdkComponents`); `registerArtifactType`,
`registerBuildTypeSourceProvider`, `registerProductFlavorSourceProvider`,
`registerJavaArtifact`, `registerMultiFlavorSourceProvider`, and
`wrapJavaSourceSet` (obsolete, stopped working in AGP 7.2.0, no replacement);
`dexOptions` (obsolete `dx` settings, no effect since AGP 7.0, no
replacement); `generatePureSplits` (configuration splits are built into app
bundles); and `aidlPackagedList` (still on `LibraryExtension` only).

This error after updating means the project still references old types:

    java.lang.ClassCastException: class com.android.build.gradle.internal.dsl.ApplicationExtensionImpl$AgpDecorated_Decorated
    cannot be cast to class com.android.build.gradle.BaseExtension

If incompatible third-party plugins block the move, opt out in
`gradle.properties` to get back the old DSL implementations and old variant
API; the new interfaces remain available, so own build logic can still move:

```properties
android.newDsl=false
```

AGP 9.4 also allows opting out individual modules; see
[Variant API module opt-out](https://developer.android.com/build/releases/agp-9-4-0-release-notes#new-dsl-opt-out).
The previous classes are deprecated in AGP 9.0, so opted-out projects see
deprecation warnings, including on the `android` block itself. **The opt-out
will be removed in AGP 10.0 (mid-2026).**

Migration can start before AGP 9.0: the new interfaces have been present for
many versions and old and new can mix. The
[AGP API reference](https://developer.android.com/reference/tools/gradle-api)
shows the API surface per version and when each class, method, and field was
added. Google is working with authors of commonly used plugins and enhancing
the Upgrade Assistant; if the new DSL or Variant API lacks a needed
capability, [file an issue](https://issuetracker.google.com/issues/new?component=192708&template=840533)
as soon as possible.

## Built-in Kotlin

AGP 9.0 introduces built-in Kotlin support and enables it by default: the
`org.jetbrains.kotlin.android` (or `kotlin-android`) plugin no longer has to
be applied to compile Kotlin sources. This simplifies the Kotlin
integration, avoids deprecated APIs, and improves performance in some cases.

On upgrading, either
[migrate to built-in Kotlin](https://developer.android.com/build/migrate-to-built-in-kotlin)
or [opt out](https://developer.android.com/build/migrate-to-built-in-kotlin#opt-out-of-built-in-kotlin).
Built-in Kotlin can also be
[selectively disabled](https://developer.android.com/build/migrate-to-built-in-kotlin#selectively-disable)
for subprojects without Kotlin sources.

## Runtime dependency on Kotlin Gradle plugin

For built-in Kotlin, AGP 9.0 has a runtime dependency on KGP 2.2.10. No KGP
version has to be declared; a declared KGP below 2.2.10 is automatically
upgraded to 2.2.10, and a KSP below 2.2.10-2.0.2 is upgraded to
2.2.10-2.0.2 to match.

To use a higher KGP or KSP, declare it in the top-level build file:

    buildscript {
        dependencies {
            // For KGP
            classpath("org.jetbrains.kotlin:kotlin-gradle-plugin:KGP_VERSION")

            // For KSP
            classpath("com.google.devtools.ksp:symbol-processing-gradle-plugin:KSP_VERSION")
        }
    }

Downgrading KGP is only possible after opting out of built-in Kotlin, which
requires KGP 2.2.10 or higher. Declare the lower version with a
[strict version](https://docs.gradle.org/current/userguide/dependency_versions.html#sec:strict-version):

    buildscript {
        dependencies {
            // For KGP
            classpath("org.jetbrains.kotlin:kotlin-gradle-plugin") {
                version { strictly("KGP_VERSION") }
            }

            // For KSP
            classpath("com.google.devtools.ksp:symbol-processing-gradle-plugin") {
                version { strictly("KSP_VERSION") }
            }
        }
    }

The minimum KGP version that can be downgraded to is 2.0.0. **Caution:** a
downgraded KGP might not be compatible with future minor releases of AGP 9
and might not work with test fixtures.

## Test fixtures and Fused Library

AGP 9.0 brings full Android Studio IDE support for
[test fixtures](https://developer.android.com/reference/tools/gradle-api/9.0/com/android/build/api/dsl/TestFixtures).

The Fused Library Plugin (Preview) publishes multiple libraries as a single
Android Library AAR, making published artifacts easier to depend on; see
[Publish multiple Android libraries as one with Fused Library](https://developer.android.com/build/publish-library/fused-library).

## Behavior changes

- AGP 9.0 uses NDK version `r28c` by default; consider specifying the NDK
  version explicitly.
- By default, consumers of a library must use the same or higher compile SDK
  version. If that is not possible, or consumers of a published library need
  more time, set
  [`AarMetadata.minCompileSdk`](https://developer.android.com/reference/tools/gradle-api/9.0/com/android/build/api/dsl/AarMetadata#minCompileSdk())
  explicitly.

Gradle property defaults flip from AGP 8.13 to 9.0 (full function,
recommendation, and opt-out for each in the detail file). Setting a property
back preserves the 8.13 behavior while upgrading:

- `false` → `true`: `android.newDsl`, `android.builtInKotlin`,
  `android.uniquePackageNames` (each library needs a distinct package name),
  `android.useAndroidx`, `android.default.androidx.test.runner`
  (`AndroidJUnitRunner` replaces the deprecated `InstrumentationTestRunner`
  default), `android.enableAppCompileTimeRClass` (apps compile against a
  non-final R class; refactor constant uses such as switch cases to chained
  if statements), `android.sdk.defaultTargetSdkToCompileSdkIfUnset`
  (target SDK defaults to compile SDK instead of min SDK; specify it
  explicitly), `android.onlyEnableUnitTestForTheTestedBuildType` (default
  project gets a single debug unit test), `android.proguard.failOnMissingFiles`
  (missing keep files now fail the build instead of being silently ignored),
  `android.r8.optimizedResourceShrinking` (R8 keeps fewer resources by
  considering classes and resources together),
  `android.r8.strictFullModeForKeepRules` (`-keep class A` no longer implies
  keeping `<init>()`), `android.r8.proguardAndroidTxt.disallowed`
  (`getDefaultProguardFile()` only supports
  `proguard-android-optimize.txt`, not `proguard-android.txt`),
  `android.r8.globalOptionsInConsumerRules.disallowed` (library and feature
  publishing fails if consumer keep files contain global options such as
  `-dontoptimize` or `-dontobfuscate`; app compilation silently ignores such
  options in pre-compiled dependencies, visible as
  `# REMOVED CONSUMER RULE:` in `configuration.txt`),
  `android.sourceset.disallowProvider` (register generated sources with the
  `Sources` API on `androidComponents`), and
  `android.custom.shader.path.required` (set `glslc.dir` in
  `local.properties` when shader compilation is enabled).
- `true` → `false`: `android.dependency.useConstraints` (constraints only in
  application device tests; accepting the default also speeds project import
  for builds with many library subprojects),
  `android.defaults.buildfeatures.resvalues`, and
  `android.defaults.buildfeatures.shaders` (enable `resValues` or `shaders`
  only in the subprojects that need them).

## Removed features

- **Embedded Wear OS app support**, no longer supported in Play, including
  the `wearApp` configurations and `AndroidSourceSet.wearAppConfigurationName`;
  see [Distribute to Wear OS](https://developer.android.com/distribute/best-practices/launch/distribute-wear).
- The **`androidDependencies` and `sourceSets` report task**.
- **Density split APK support** and its APIs; use
  [app bundles](https://developer.android.com/guide/app-bundle) to split by
  screen density on AGP 9.0 or higher.

## Changed DSL

The parameterization of
[`CommonExtension`](https://developer.android.com/reference/tools/gradle-api/9.0/com/android/build/api/dsl/CommonExtension)
is removed — a source-level breaking change — and its block methods move to
`ApplicationExtension`, `LibraryExtension`, `DynamicFeatureExtension`, and
`TestExtension`. Refactor Gradle plugin code that uses the type parameters or
block methods; for example `defaultConfig { ... }` on a `CommonExtension`
becomes `defaultConfig.apply { ... }`, and
`CommonExtension<*, *, *, *, *, *>` becomes plain `CommonExtension`. For
plugins targeting a range of AGP versions, using the getter directly is
binary compatible with AGP versions lower than 9.0. The before/after code is
in the detail file.

## Removed DSL, APIs, and Gradle properties

Full lists with replacements are in the detail file. In brief:

- Removed DSL: `AndroidSourceSet.jni` and `BuildType.isRenderscriptDebuggable`
  (not functional), `AndroidSourceSet.wearAppConfigurationName`,
  `DependencyVariantSelection` (replaced by `DependencySelection`, exposed as
  `kotlin.android.localDependencySelection`),
  `Installation.installOptions(String)` (mutable `installOptions` property),
  the never-stabilized `PostProcessing` block,
  `ProductFlavor.setDimension` (the `dimension` property),
  `LanguageSplitOptions` (only for deprecated Google Play Instant), and
  `DensitySplit` (use App Bundles).
- Removed APIs, mostly renames: `AndroidComponentsExtension.finalizeDSl` →
  `finalizeDsl`; `Component.transformClassesWith` and
  `Component.setAsmFramesComputationMode` → the `Instrumentation` equivalents;
  `ComponentBuilder.enabled` → `enable`;
  `DependenciesInfoBuilder.includedInApk`/`includedInBundle` →
  `includeInApk`/`includeInBundle`; `GeneratesApk.targetSdkVersion` →
  `targetSdk`; `Variant.minSdkVersion`/`maxSdkVersion`/`targetSdkVersion` →
  `minSdk`/`maxSdk`/`targetSdk`; `Variant.unitTest` and
  `VariantBuilder.enableUnitTest` (now on `HasUnitTest`/`HasUnitTestBuilder`
  subtypes); `VariantBuilder.targetSdk`/`targetSdkPreview` (use
  `GeneratesApkBuilder`); `VariantBuilder.unitTestEnabled` → `enableUnitTest`;
  `VariantOutput.enable` → `enabled`; the deprecated, disabled
  `FeaturePlugin` and `FeatureExtension`; and
  `BaseExtension.registerTransform` (kept only to compile against the latest
  AGP while targeting running on AGP 4.2 or lower).
- Removed Gradle properties `android.defaults.buildfeatures.aidl` and
  `android.defaults.buildfeatures.renderscript`: enable AIDL or RenderScript
  per subproject with `buildFeatures { aidl = true }` /
  `buildFeatures { renderScript = true }`. These features have been disabled
  by default since AGP 8.0 or lower.
- Enforced properties — AGP 9.0 errors if they are set, and the Upgrade
  Assistant will not upgrade projects using them:
  `android.r8.integratedResourceShrinking` (resource shrinking always runs
  as part of R8 now) and `android.enableNewResourceShrinker.preciseShrinking`
  (precise resource shrinking is always used now).

## R8 changes

Included in AGP 9.0.0 (detail in the detail file):

- New `-processkotlinnullchecks` option (`keep`, `remove_message`, `remove`)
  for Kotlin `Intrinsics` null checks; default `remove_message`, and the
  strongest value wins if specified multiple times.
- Keep rules no longer propagate keep info to synthesized companion methods
  for desugared interface methods; the `minSdk < 24` library-merge use case
  that relied on this is unsupported, with a desugar-then-R8 workaround.
- The default emitted source file becomes `r8-map-id-<MAP_ID>` (full map
  hash; in AGP from 8.12.0) when retracing is required, unless a custom
  `-renamesourcefileattribute` is set; ProGuard compatibility mode needs
  `-keepattributes SourceFile` removed for it to take effect.
- L8 core library desugaring uses minimized synthetic class names (for
  example `$1` instead of names containing `$$ExternalSynthetic`), shrinking
  the DEX string pool.
- `-addconfigurationdebugging` support is removed; using it warns.
- Generating L8 keep rules from D8/R8 is removed for direct D8/R8 command
  line and API users (`setDesugaredLibraryKeepRuleConsumer` methods and
  `--desugared-lib-pg-conf-output`); use `TraceReferences`.

## Fixed issues

AGP 9.0.0 fixed issues across Android Gradle Plugin, Lint, Lint Integration,
and Shrinker (R8) are listed in full in the detail file.

## Detail Files

- `~/workspace/custom-skills/agp-9-upgrade/agp-9-0-0-behavior-defaults.md` — the full behavior-change table and all 18 Gradle property default flips from AGP 8.13, each with its function, recommendation, and opt-out; open with `muse.read` when a flipped default breaks a build or a property needs setting back.
- `~/workspace/custom-skills/agp-9-upgrade/agp-9-0-0-removed-apis.md` — deprecated `android`-block APIs with replacement code, removed features, the `CommonExtension` change with before/after code, and every removed DSL member, removed API, and removed or enforced Gradle property; open with `muse.read` when build logic or a plugin references a missing or renamed API.
- `~/workspace/custom-skills/agp-9-upgrade/agp-9-0-0-r8-and-fixed-issues.md` — the full R8 changes (null-check processing, companion-method keep rules, `r8-map-id` source files, L8 synthetic names and rule generation) and the complete AGP 9.0.0 fixed-issues list; open with `muse.read` for R8 behavior questions or to check whether a specific issue was fixed in 9.0.0.
