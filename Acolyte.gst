<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<gameSystem id="a6c0a1e0-0001-4a01-8000-000000000001" name="Acolyte V3" revision="1" battleScribeVersion="2.03" xmlns="http://www.battlescribe.net/schema/gameSystemSchema">
  <costTypes>
    <costType id="a6c0a1e0-0001-4a01-8000-000000000002" name="EP" defaultCostLimit="5" hidden="false"/>
    <costType id="a6c0a1e0-0001-4a01-8000-000000001301" name="Reference EP (provisional)" defaultCostLimit="0" hidden="true"/>
    <costType id="a6c0a1e0-0001-4a01-8000-000000001302" name="Reference WP (provisional)" defaultCostLimit="0" hidden="true"/>
  </costTypes>
  <profileTypes>
    <profileType id="a6c0a1e0-0001-4a01-8000-000000000010" name="Acolyte Profile">
      <characteristicTypes>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000011" name="M"/>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000012" name="APL"/>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000013" name="BS"/>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000014" name="WS"/>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000015" name="SV"/>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000016" name="W"/>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000017" name="Level"/>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000018" name="XP"/>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000019" name="Follower Capacity"/>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000020" name="Wargear Capacity"/>
      </characteristicTypes>
    </profileType>
    <profileType id="a6c0a1e0-0001-4a01-8000-000000000030" name="Operative Profile">
      <characteristicTypes>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000031" name="M"/>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000032" name="APL"/>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000033" name="BS"/>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000034" name="WS"/>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000035" name="SV"/>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000036" name="W"/>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000037" name="Wargear Capacity"/>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000038" name="Follower Capacity Cost"/>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000039" name="Keywords"/>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000046" name="Reference Hit (provisional)"/>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000047" name="Reference Equipment Capacity (provisional)"/>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000048" name="Source Status"/>
              <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000091" name="Level"/>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000092" name="XP"/>
      </characteristicTypes></profileType>
    <profileType id="a6c0a1e0-0001-4a01-8000-000000000040" name="Weapon Profile">
      <characteristicTypes>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000041" name="Range"/>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000042" name="Attacks"/>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000043" name="Hit"/>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000044" name="Damage"/>
        <characteristicType id="a6c0a1e0-0001-4a01-8000-000000000045" name="Special Rules"/>
      </characteristicTypes>
    </profileType>
  </profileTypes>
  <forceTypes>
    <forceType id="a6c0a1e0-0001-4a01-8000-000000000050" name="Acolyte Retinue" minSelections="1" maxSelections="1" minPoints="0.0" maxPoints="-1.0" minPercentage="0" maxPercentage="-1" countTowardsParentMinSelections="false" countTowardsParentMaxSelections="false" countTowardsParentMinPoints="false" countTowardsParentMaxPoints="false" countTowardsParentMinPercentage="false" countTowardsParentMaxPercentage="false">
      <categories>
        <category id="a6c0a1e0-0001-4a01-8000-000000000051" name="Retinue" minSelections="1" maxSelections="1" minPoints="0.0" maxPoints="-1.0" minPercentage="0" maxPercentage="-1" countTowardsParentMinSelections="false" countTowardsParentMaxSelections="false" countTowardsParentMinPoints="false" countTowardsParentMaxPoints="false" countTowardsParentMinPercentage="false" countTowardsParentMaxPercentage="false">
          <modifiers/>
        </category>
        <category id="a6c0a1e0-0001-4a01-8000-000000003300" name="Configuration" minSelections="0" maxSelections="-1" minPoints="0.0" maxPoints="-1.0" minPercentage="0" maxPercentage="-1" countTowardsParentMinSelections="false" countTowardsParentMaxSelections="false" countTowardsParentMinPoints="false" countTowardsParentMaxPoints="false" countTowardsParentMinPercentage="false" countTowardsParentMaxPercentage="false"><modifiers/></category>
      </categories>
      <forceTypes/>
    </forceType>
  </forceTypes>
  <categoryEntries/>
  <sharedProfiles/>
  <sharedRules/>
</gameSystem>