# AGP 9.0 R8 changes and fixed issues

Detail for `references/android/build/releases/agp-9-0-0-release-notes.md`: the full R8 changes in AGP 9.0.0 and the complete fixed-issues list for Android Gradle plugin 9.0.0, Lint, Lint Integration, and Shrinker (R8).

## R8 changes

The following R8 changes are included in AGP 9.0.0.

### New configuration option `-processkotlinnullchecks`

We've added the new R8 option `-processkotlinnullchecks` to configure R8 for
processing Kotlin null checks. The option takes a mandatory argument that must
be one of the following three values: `keep`, `remove_message` and `remove`.
The option processes the following null checks added by the Kotlin
compiler:

    class kotlin.jvm.internal.Intrinsics {
      void checkNotNull(java.lang.Object);
      void checkNotNull(java.lang.Object, java.lang.String);
      void checkExpressionValueIsNotNull(
          java.lang.Object, java.lang.String);
      void checkNotNullExpressionValue(
          java.lang.Object, java.lang.String);
      void checkReturnedValueIsNotNull(
          java.lang.Object, java.lang.String);
      void checkReturnedValueIsNotNull(
          java.lang.Object, java.lang.String, java.lang.String);
      void checkFieldIsNotNull(java.lang.Object, java.lang.String);
      void checkFieldIsNotNull(
          java.lang.Object, java.lang.String, java.lang.String);
      void checkParameterIsNotNull(java.lang.Object, java.lang.String);
      void checkNotNullParameter(java.lang.Object, java.lang.String);
    }

The option values, ordered from the weakest to the strongest, have the
following effect:

- `keep` doesn't change the checks.
- `remove_message` rewrites each check method call to a call to `getClass()` on the first argument of the call (effectively keeping the null check, but without any message).
- `remove` completely removes the checks.

By default R8
uses `remove_message`. Any specification of `-processkotlinnullchecks`
will override that. If specified multiple times the strongest value is
used.

### Stop propagating keep info to companion methods

When keep rules match interface methods that are subject to desugaring,
R8 previously internally transferred the *disallow optimization* and *disallow
shrinking* bits to the synthesized companion methods.

Starting with AGP 9.0, keep rules no longer apply to
companion methods. This is consistent with the fact that keep rules are
not applicable to other compiler synthesized fields/methods/classes.

By transferring the *disallow optimization* and *disallow shrinking* bits to
the companion methods, the following use case was previously supported:

1. Compile a library with `default`/`static`/`private` interface methods to DEX with `minSdk` \< 24 and rules that keep the interface methods.
2. Compile an app with the library on classpath and `-applymapping`.
3. Merge the app and the library.

Note that this only works with `-applymapping` since the `disallow
obfuscation` bit is not transferred to the companion methods---that is, the
companion classes generated from step 1 would have obfuscated method
names.

Going forward this use case is no longer supported for `minSdk` \<
24. The workaround is to do the following:

1. Desugar the library with `default`/`static`/`private` interface methods to class files with `minSdk` \< 24.
2. Compile the desugared artifact using R8 and rules that keep the interface methods on the companion classes.
3. Compile the app with the library on classpath.
4. Merge the app and the desugared artifact.

Another side effect of this is that it is no longer possible to keep the
inner class and enclosing method attributes for anonymous and local classes
inside interface companion methods.

### Change the default emitted source file to `r8-map-id-<MAP_ID>`

This change is in AGP starting from 8.12.0.

The default emitted source file attribute for a class changes from
`SourceFile` to `r8-map-id-<MAP_ID>` when retracing is required (that is,
when either obfuscation or optimization is enabled).

Given an obfuscated stack trace, the new source file attribute makes it
possible to extract the ID of the mapping file that is required for
retracing, which can be used to support
[automated retracing of stack traces in Logcat](https://developer.android.com/studio/preview/features#logcat-retrace).

If a custom source file attribute is used (`-renamesourcefileattribute`)
this custom source file attribute continues to take precedence.

In ProGuard compatibility mode (when `gradle.properties` contains
`android.enableR8.fullMode=false`), emitting a source file attribute of
`r8-map-id-<MAP_ID>` only takes effect if the `SourceFile`
attribute is *not* kept. Apps that use ProGuard compatibility mode and want
to include the mapping file ID in their stack traces should remove
`-keepattributes SourceFile` (or migrate to R8 full mode).

The map ID used in `r8-map-id-<MAP_ID>` is the full map hash, and not a 7
character prefix of the map hash which was previously used.

### Enable use of minimized synthetic names in L8 desugaring

The name of synthetic classes generated by D8 normally contains the substring
`$$ExternalSynthetic` that tells you that this is a synthetic generated by D8.
Moreover, the name of the synthetic also encodes the synthetic kind (for
example, `Backport`, `Lambda`). This has a negative impact on the resulting DEX
size, since the class names take up more space in the string pool.

AGP 9.0 configures L8 (core library desugaring) so that the DEX
file containing all `j$` classes uses a new shortened class name format
for synthetic classes. The new class name uses a numeric ID (for example, `$1`).

### Remove support for `-addconfigurationdebugging`

AGP 9.0 removes support for `-addconfigurationdebugging`. The compiler now
reports a warning if the flag is used.

### Remove support for generating L8 rules from D8/R8

This change is only relevant for developers using the D8/R8 command line or
APIs directly.

R8 9.0 removes support for generating keep rules for L8 from D8 and R8.
You should instead use `TraceReferences` for this purpose.

More specifically, the methods
`D8Command.builder.setDesugaredLibraryKeepRuleConsumer` and
`R8Command.Builder.setDesugaredLibraryKeepRuleConsumer` are removed, and the
support for `--desugared-lib-pg-conf-output` is removed from the command line
options of D8 and R8.

## Fixed issues

### Android Gradle plugin 9.0.0

Fixed Issues **Android Gradle Plugin** [Issue #171293712](https://issuetracker.google.com/issues/171293712) Feature Request: Inject ideal AGP version as a property [Issue #443976533](https://issuetracker.google.com/issues/443976533) Stabilize SingleArtifact.VERSION_CONTROL_INFO_FILE [Issue #223643506](https://issuetracker.google.com/issues/223643506) androidTest connectedCheck logcat output is broken [Issue #386221070](https://issuetracker.google.com/issues/386221070) Built-in Kotlin support in AGP should not synchronize with the Kotlin sourcesets [Issue #460094802](https://issuetracker.google.com/issues/460094802) missingDimensionStrategy prefers a flavor matching its own name even from an unrelated dimension [Issue #471410336](https://issuetracker.google.com/issues/471410336) AGP 9.0.0-rc01 doesn't resolve Kotlin libraries via kotlin() function [Issue #450851465](https://issuetracker.google.com/issues/450851465) Built-in-kotlin does not publish kotlin-stdlib dependency constraint in maven pom [Issue #420592288](https://issuetracker.google.com/issues/420592288) Add a test case for divergence between compileSdk and targetSdk [Issue #449153004](https://issuetracker.google.com/issues/449153004) empty resConfigs value leads to obscure aapt error [Issue #447375921](https://issuetracker.google.com/issues/447375921) Pure Java project have dependency on kotlin stdlib. [Issue #368600704](https://issuetracker.google.com/issues/368600704) Remove deprecated KotlinMultiplatformAndroidCompilationBuilder properties in AGP 9.0 [Issue #445209309](https://issuetracker.google.com/issues/445209309) \`com.android.tools.build:gradle:9.0.0-alpha05\` should have an api dependency on KGP and gradle-api [Issue #452645779](https://issuetracker.google.com/issues/452645779) Rename com.android.experimental.built-in-kotlin Gradle plugin [Issue #446220448](https://issuetracker.google.com/issues/446220448) AGP9: \`variant.sources.kotlin!!.addGeneratedSourceDirectory()\` is not working [Issue #448450771](https://issuetracker.google.com/issues/448450771) Aar metadata checks on compile Sdk uses the old DSL [Issue #441523448](https://issuetracker.google.com/issues/441523448) Remove deprecated \`com.android.build.api.dsl.ManagedDevices.devices\` property [Issue #433758231](https://issuetracker.google.com/issues/433758231) Fail android library publishing if consumer keep file contains -dontobfuscate [Issue #241955408](https://issuetracker.google.com/issues/241955408) No Options to Print Mapping for Optimized Resources [Issue #436595826](https://issuetracker.google.com/issues/436595826) Make it an error to call finalizeDsl after this phase has been passed [Issue #457089670](https://issuetracker.google.com/issues/457089670) AGP initializes jetifier config even when jetifier is disabled [Issue #452246814](https://issuetracker.google.com/issues/452246814) built in kotlin does not add kotlinStdlib as a compile time dependency when \`kotlin.stdlib.default.dependency\` is true to module and pom files [Issue #442250902](https://issuetracker.google.com/issues/442250902) New optimization DSL does not create configuration.txt by default [Issue #443587266](https://issuetracker.google.com/issues/443587266) AGP 8.13.0 fails to verify nav graph in a module [Issue #444260628](https://issuetracker.google.com/issues/444260628) AGP uses deprecated Gradle API: multi-string notation [Issue #347732357](https://issuetracker.google.com/issues/347732357) Warn users trying to use legacy multidex library with minSdkVersion \>=21 [Issue #333831734](https://issuetracker.google.com/issues/333831734) A build fails if there are code generation tasks [Issue #446123111](https://issuetracker.google.com/issues/446123111) With \`android.builtInKotlin=false\` and \`android.newDsl=false\` and \`android.enableLegacyVariantApi=false\`, using \`kotlin-android\` plugin will fail with "API 'applicationVariants' is obsolete" [Issue #443037365](https://issuetracker.google.com/issues/443037365) Built-in Kotlin fails to resolve unversioned kotlin-stdlib when kotlin.stdlib.default.dependency=false [Issue #445967244](https://issuetracker.google.com/issues/445967244) DexData opens a file without closing, preventing cleanup [Issue #368609737](https://issuetracker.google.com/issues/368609737) AndroidSourceDirectorySet should stop extending PatternFilterable in AGP 9.0 [Issue #389707041](https://issuetracker.google.com/issues/389707041) Test Fixture Error in test only modules [Issue #353249347](https://issuetracker.google.com/issues/353249347) Incorrect error when using context receivers in test fixtures [Issue #351046197](https://issuetracker.google.com/issues/351046197) Incorrect IDE errors for Kotlin code in testFixtures [Issue #446889652](https://issuetracker.google.com/issues/446889652) \`legacy-kapt\` plugin skips annotation processing unlike \`kotlin-kapt\` [Issue #446492061](https://issuetracker.google.com/issues/446492061) compileSdkSpec.minorApiLevel is not working with SettingsExtension [Issue #429253579](https://issuetracker.google.com/issues/429253579) \[fused lib - public\] Generated fused library does not include sources [Issue #149770867](https://issuetracker.google.com/issues/149770867) extractNativeLibs and useEmbeddedDex should not be coming from the manifest [Issue #449114518](https://issuetracker.google.com/issues/449114518) Warnings from R8 in AGP 9.0.0-alpha09 [Issue #368426598](https://issuetracker.google.com/issues/368426598) Remove deprecated AndroidSourceSet.jni in AGP 9.0 [Issue #368484483](https://issuetracker.google.com/issues/368484483) Remove Installation.installOptions() in AGP 9.0 [Issue #368482484](https://issuetracker.google.com/issues/368482484) Remove BuildType.isRenderscriptDebuggable in AGP 9.0. [Issue #428646179](https://issuetracker.google.com/issues/428646179) Remove android.defaults.buildfeatures.renderscript [Issue #436887358](https://issuetracker.google.com/issues/436887358) \`com.android.kotlin.multiplatform.library\` crashes with Gradle Managed Devices [Issue #428645763](https://issuetracker.google.com/issues/428645763) Remove \`android.defaults.buildfeatures.aidl\` defaults gradle.properties flags [Issue #294183018](https://issuetracker.google.com/issues/294183018) Fail build when proguard file does not exist [Issue #254305041](https://issuetracker.google.com/issues/254305041) remove buildconfig defaults gradle.properties flags [Issue #280674230](https://issuetracker.google.com/issues/280674230) Change the app's targetSdk default value to be based on compileSdk instead of minSdk [Issue #436878535](https://issuetracker.google.com/issues/436878535) When \`isIncludeAndroidResources\` is enabled, \`process{Variant}UnitTestManifest\` fails to merge tools:overrideLibrary usages in AGP 8.12.0 [Issue #411739086](https://issuetracker.google.com/issues/411739086) AGP causing deprecation warnings in Gradle for JVM test tasks [Issue #235457021](https://issuetracker.google.com/issues/235457021) DependencyReportTask is incompatible with the configuration cache [Issue #369246556](https://issuetracker.google.com/issues/369246556) Switch default source/target Java version from Java 8 to Java 11 in AGP 9.0 [Issue #258855275](https://issuetracker.google.com/issues/258855275) Flip android.useAndroidX default to true [Issue #442763200](https://issuetracker.google.com/issues/442763200) Better exception when applying kapt plugin with built-in Kotlin. [Issue #441679226](https://issuetracker.google.com/issues/441679226) android.proguard.failOnMissingFiles is not working for consumerProguardFiles [Issue #443051391](https://issuetracker.google.com/issues/443051391) Update Kotlin Gradle plugin dependency to 2.2.10 [Issue #429981132](https://issuetracker.google.com/issues/429981132) Create KotlinJvmAndroidCompilation using KGP API [Issue #442869731](https://issuetracker.google.com/issues/442869731) Kotlin explicit API mode applied to test sources **Lint** [Issue #430991549](https://issuetracker.google.com/issues/430991549) AGP 8.11.0: lintAnalyzeRelease task crashes when applying .gradle.kts files with apply(from = "...") [Issue #441536820](https://issuetracker.google.com/issues/441536820) Lint ChecksSdkIntAtLeast Check does not check if the annotated value is correct [Issue #446696613](https://issuetracker.google.com/issues/446696613) Built-in Kotlin does not add .kotlin_module to META-INF [Issue #449031505](https://issuetracker.google.com/issues/449031505) Lint classpath contains duplicate classes at different versions [Issue #448148350](https://issuetracker.google.com/issues/448148350) Overriding private resources workaround not working (tools:override = "true") [Issue #405676712](https://issuetracker.google.com/issues/405676712) Bug: removal of unused resources doesn't also remove the translations of them, and doesn't ask about it either [Issue #440415636](https://issuetracker.google.com/issues/440415636) Lint throwing warning "Could not clean up K2 caches" **Lint Integration** [Issue #460068798](https://issuetracker.google.com/issues/460068798) AndroidLintAnalysisTask cache misses across different JDK vendors or minor versions due to systemPropertyInputs.javaVersion differences [Issue #444447002](https://issuetracker.google.com/issues/444447002) Lint automatically uses latest installed SDK despite compileSdk, doesn't register as task input and breaks caching **Shrinker (R8)** [Issue #454927488](https://issuetracker.google.com/issues/454927488) R8 optimized resource shrinking silently fails if using final resource IDs

